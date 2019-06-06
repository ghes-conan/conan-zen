#include <iostream>

#include "zen/zen.h"

#include <chrono>
#include <iostream>

namespace sc = std::chrono;

struct MySimulator : zen::Simulator {
  virtual void handle(const zen::ControlMessage&) {}
  // Simplified version of what a Simulator may do
  virtual void handle(const zen::OEAction& msg) {
    using namespace std::chrono_literals;
    auto ack_time = zen::Clock::now() + 10us;
    timer_->setAt(ack_time, [this, ack_time] { processOutbound(ack_time); });
    outbound_actions_.push(msg);
  }
  virtual void handle(const zen::MDTransaction& txn) {
    (void)txn;
    std::cout << "Received a txn: " << txn.ts << '\n';
  }
  virtual std::queue<zen::OEUpdate>& oeUpdates() { return oe_updates_; }
  void processOutbound(zen::Clock::time_point tp) {
    auto ack_time_epoch = tp.time_since_epoch().count();
    zen::OEUpdate oe_update;
    oe_update.msgtype = zen::OEUpdateType::ServerAck;
    oe_update.timestamp = ack_time_epoch;
    while (!outbound_actions_.empty()) {
      auto& msg = outbound_actions_.front();
      if (msg.timestamp > ack_time_epoch) break;
      oe_update.client_id = msg.client_id;
      oe_update.zen_order_id = msg.zen_order_id;
      auto& sack = *reinterpret_cast<zen::ServerAck*>(oe_update.body);
      sack.sent_timestamp = ack_time_epoch;
      oe_updates_.push(oe_update);
      outbound_actions_.pop();
    }
  }

  std::queue<zen::OEAction> outbound_actions_;
  zen::ClientOrderID cl_ord_id_ = 0;
  std::queue<zen::OEUpdate> oe_updates_;
};

struct MyListener : public zen::Listener {
  MyListener(const zen::ProductRepository& product_repo)
      : product_repo_(product_repo) {}

  void setClient(zen::Client* client) { client_ = client; }

  void onConnected() override {}
  void onConnectReject(zen::ConnectRejectReason reason) override {
    (void)reason;
  }
  void onDisconnected(zen::DisconnectReason reason) override { (void)reason; }
  void onServerAck(zen::Order* order, const zen::ServerAck& msg) override {
    handleOE(order, msg);
  }
  void onServerReject(zen::Order* order,
                      const zen::ServerReject& msg) override {
    handleOE(order, msg);
  }
  void onNewAck(zen::Order* order, const zen::NewAck& msg) override {
    handleOE(order, msg);
  }
  void onCancelAck(zen::Order* order, const zen::CancelAck& msg) override {
    handleOE(order, msg);
  }
  void onNewReject(zen::Order* order, const zen::NewReject& msg) override {
    handleOE(order, msg);
  }
  void onCancelReject(zen::Order* order,
                      const zen::CancelReject& msg) override {
    handleOE(order, msg);
  }
  void onFill(zen::Order* order, const zen::Fill& msg) override {
    handleOE(order, msg);
  }
  void onElimination(zen::Order* order, const zen::Elimination& msg) override {
    handleOE(order, msg);
  }

  template <typename MsgT>
  void handleOE(zen::Order* order, const MsgT& msg) {
    std::cout << "order update: " << order->zen_order_id
              << ", msg: " << msg.s_msgtype << '\n';
  }

  void onMD(const zen::MDSnapshotPacketBegin&) override {}
  void onMD(const zen::MDPacketBegin&) override {}
  void onMD(const zen::MDPacketEnd&) override {}
  void onMD(const zen::MDLevelExecuteMsg& msg) override {
    const zen::LevelBookShelf& book_shelf =
        client_->bookManager().get(msg.zen_product_id);
    const auto& product = product_repo_.getProductByID(msg.zen_product_id);

    std::cout << product.ticker << std::endl;
    std::cout << "BOOK CHANGED: " << book_shelf.changed << std::endl;
    std::cout << "#############CURR############\n";
    std::cout << "BUY:" << std::endl;
    for (const auto& level : book_shelf.curr.buySide()) {
      std::cout << level.qty << ' ' << level.num_orders << ' '
                << level.tick_price << std::endl;
    }
    std::cout << "SELL:" << std::endl;
    for (const auto& level : book_shelf.curr.sellSide()) {
      std::cout << level.qty << ' ' << level.num_orders << ' '
                << level.tick_price << std::endl;
    }
    std::cout << "#############PREV############\n";
    std::cout << "BUY:" << std::endl;
    for (const auto& level : book_shelf.prev.buySide()) {
      std::cout << level.qty << ' ' << level.num_orders << ' '
                << level.tick_price << std::endl;
    }
    std::cout << "SELL:" << std::endl;
    for (const auto& level : book_shelf.prev.sellSide()) {
      std::cout << level.qty << ' ' << level.num_orders << ' '
                << level.tick_price << std::endl;
    }

    std::cout << "-------------" << std::endl;
  }
  void onMD(const zen::MDLevelAddMsg& msg) override {
    zen::NewOrder order{zen::ZenPrice{1234},   msg.zen_product_id, 10, msg.side,
                        zen::OrderType::Limit, zen::TIF::DAY};
    client_->sendNew(order);
  }
  void onMD(const zen::MDLevelModMsg&) override {}
  void onMD(const zen::MDLevelDelMsg&) override {}
  void onMD(const zen::MDLevelDelThruMsg&) override {}
  void onMD(const zen::MDLevelDelFromMsg&) override {}
  // Implement this function and check for MDMatchEventMsg & 128 == 1 to check
  // if the event has completed
  void onMD(const zen::MDMatchEventMsg&) override {}
  // Implement this function if you care about getting the snapshot of the
  // level book
  void onMD(const zen::MDSnapshotLevelAddMsg&) override {}
  // Implement this function if you want to be notified when the channel exits
  // snapshot
  void onMD(const zen::MDChannelSync&) override {}
  // Return 'true' if you want to enter snapshot recovery mode.
  bool onMD(const zen::MDChannelGap&) override { return false; }
  // Return 'true' if you want to enter the snapshot recovery mode.
  bool onBookError(zen::ZenProductID, zen::LevelBookErrorReason) override {
    return false;
    // throw std::runtime_error("BookError!!!");
  }

  void onMcastMessage(const zen::McastMessage&) override {  }

 private:
  const zen::ProductRepository& product_repo_;
  zen::Client* client_ = nullptr;
};

struct MyTrader {
  MyTrader() : listener_(product_repo) {
    std::vector<zen::ExchangeProduct> products;
    products.emplace_back(
        zen::ExchangeProduct{zen::Exchange::CME, 18720, true});
    client_ =
        zen::makeClient(zen::ZenStrategyID(0), "SimClient", &listener_, product_repo, products);
    listener_.setClient(client_.get());
  }

  zen::PollResult poll() { return client_->poll(); }

  zen::Client* client() { return client_.get(); }

 private:
  zen::ProductRepository product_repo;
  MyListener listener_;
  std::unique_ptr<zen::Client> client_;
};
