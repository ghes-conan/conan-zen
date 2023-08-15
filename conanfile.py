from conans import ConanFile, CMake
import os
import zen_meta


class ZenConan(ConanFile):
    name = zen_meta.name
    version = zen_meta.version
    url = "http://github.vaticlabs.net/conan/conan-zen"
    homepage = "http://github.vaticlabs.net/vatic/zen"
    settings = "os", "compiler", "build_type", "arch"
    generators = ("cmake", "cmake_find_package", "cmake_paths")
    license = "vatic"
    description = "Fast infrastructure lib of Vatic"
    exports = ["zen_meta.py"]
    requires = (
        "boost/1.77.0",
        "fmt/8.0.1",
        "nlohmann_json/3.11.2",
        "range-v3/0.4.0@ericniebler/stable",
        "yaml-cpp/0.7.0",
        "google-cloud-cpp/1.30.1",
        "sole/1.1.0@vatic/stable",
        "ms-gsl/3.1.0",
        "benchmark/1.5.5",
        "libpqxx/7.6.0",
        "verilator/4.022@vatic/stable",
        "Papi/5.7.0@vatic/stable",
        "parallel-hashmap/1.33",
        "zlib/1.2.12",
        "lz4/1.9.4",
        "date/3.0.1",
    )
    build_requires = (
        "gtest/cci.20210126",
        "protobuf/3.17.1",
        "verax/6.0.3@vatic/stable",
        "magic_enum/0.6.6"
    )
    options = {"fPIC": [True, False]}
    default_options = {"fPIC": True, "date:use_system_tz_db": True}

    def source(self):
        self.run("GIT_LFS_SKIP_SMUDGE=1 git clone git@github.vaticlabs.net:vatic/zen.git")
        self.run("cd zen && git checkout v{}".format(self.version))
    # https://docs.conan.io/en/latest/howtos/cmake_install.html#reuse-cmake-install
    def _configure_cmake(self):
        cmake = CMake(self)
        cmake.definitions["ZEN_CONAN_RELEASE"] = 1
        cmake.definitions["ZEN_CONAN_PROFILE"] = os.environ["ZEN_CONAN_PROFILE"]
        if self.options.fPIC:
            cmake.definitions["CMAKE_POSITION_INDEPENDENT_CODE"] = True

        cmake.configure(source_folder="zen")
        return cmake

    def build(self):
        cmake = self._configure_cmake()
        cmake.build(target="mktaccess")
        cmake.build(target="mktdata")
        cmake.build(target="order_entry")
        cmake.build(target="histmd")
        cmake.build(target="productdb")
        cmake.build(target="protos")

    def package(self):
        cmake = self._configure_cmake()
        cmake.install()

    def package_info(self):
        self.cpp_info.libs.extend(["mktaccess", "zcap", "net", "fdk", "base", "utils", "zstream", "histmd", "mktdata", "productdb", "order_entry", "protos"])

        # add other libs that we depend on
        self.cpp_info.libs.append("ciul1")
        self.cpp_info.libs.append("onload_ext")
        self.cpp_info.libs.append("onload_zf_static")
        self.cpp_info.libs.append("pcap")
        self.cpp_info.libs.append("z")
        self.cpp_info.libs.append("pthread")
        self.cpp_info.libs.append("cgroup")
        self.cpp_info.libs.append("atomic")
        self.cpp_info.libs.append("rt")
