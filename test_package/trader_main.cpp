#include "trader.h"

// Before running this, remember to set these global env variables:
//
// export ZFEED_CFG=~/workspace/dev/zen-client/config_sim.yaml
// export ZEN_PRODUCT_CFG=~/workspace/dev/zen-client/product_cfg.yaml

// Explanation about these variables:
//
// ZFEED_CFG: Path to ZFeed configuration which is used in sim for determining
// where archive files are and in live for determining what shmem queues/DMA to
// poll on
//
// ZEN_PRODUCT_CFG: Path to product configuration file which is used to hydrate
// the ProductRepository singleton

int main() {
  MyTrader trader;
  MySimulator simulator;
  trader.client()->setSimulator(&simulator);

  trader.client()->sync();
  /*while (true) {
    auto result = trader.poll();
    if (result != zen::PollResult::Success) {
      break;
    }
  }*/
}
