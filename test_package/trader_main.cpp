#include "trader.h"

// Before running this, remember to set these global env variables:
//
// export ZEN_PRODUCT_CFG=~/workspace/dev/zen-client/product_cfg.yaml

// Explanation about these variables:
//
// ZEN_PRODUCT_CFG: Path to product configuration file which is used to hydrate
// the ProductRepository singleton

int main() {
  MyTrader trader;
  MySimulator simulator;
  //trader.context()->configureStreams("streams_sim.yaml");
  trader.context()->registerSimulator(&simulator, 42);
  simulator.timer_ = &trader.context()->timer();
  //trader.context()->sync();
}
