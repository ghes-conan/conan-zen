import os

from conans import ConanFile, CMake, tools


class ZenTestConan(ConanFile):
    settings = "os", "compiler", "build_type", "arch"
    generators = ("cmake", "cmake_paths")

    def build(self):
        cmake = CMake(self)
        # Current dir is "test_package/build/<build_id>" and CMakeLists.txt is
        # in "test_package"
        cmake.configure()
        cmake.build()

    def test(self):
        self.run("ZEN_PRODUCT_CFG=product_cfg.yaml ZFEED_CFG=config_sim.yaml {}".format(os.path.join("bin", "trader")), run_environment=True)
