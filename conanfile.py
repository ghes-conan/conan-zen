import os

from conans import CMake, ConanFile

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
        "protobuf/3.21.9",
        "google-cloud-cpp/2.12.0",
        "sole/1.1.0@vatic/stable",
        "ms-gsl/3.1.0",
        "benchmark/1.5.5",
        "libpqxx/7.6.0",
        "verilator/4.022@vatic/stable",
        "Papi/5.7.0@vatic/stable",
        "parallel-hashmap/1.33",
        "lz4/1.9.4",
        "date/3.0.1",
        "clickhouse-cpp/2.5.1",
        "libaio/0.3.113",
        # Required override for google-cloud-cpp
        "abseil/20220623.0",
        "openssl/3.1.1",
        "libcurl/8.2.0",
        "verax/7.1.4@vatic/stable",
        "zlib/1.2.13",
        "crc32c/1.1.2",
        "tsl-robin-map/1.2.1",
        "zstd/1.5.6",
        "arrow/17.0.0",
    )
    build_requires = ("gtest/cci.20210126", "magic_enum/0.6.6")
    options = {"fPIC": [True, False]}
    default_options = {
        "fPIC": True,
        "date:use_system_tz_db": True,
        # Maintainers of prebuilt libcurl are building on Ubuntu which embeds a bad ca-bundle path
        "libcurl:with_ca_bundle": "/etc/pki/tls/certs/ca-bundle.crt",
        "boost:zstd": True,
    }

    def source(self):
        self.run(
            "GIT_LFS_SKIP_SMUDGE=1 git clone git@github.vaticlabs.net:vatic/zen.git"
        )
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
        cmake.build(target="risk")
        cmake.build(target="product_repository")
        cmake.build(target="mktaccess")
        cmake.build(target="mktdata")
        cmake.build(target="order_entry")
        cmake.build(target="histmd")
        cmake.build(target="productdb")
        cmake.build(target="protos")
        cmake.build(target="simulation")

    def package(self):
        cmake = self._configure_cmake()
        cmake.install()

    def package_info(self):
        # [Note]
        # The ordering of these libraries matter.
        # If library A depends on library B, A must appear before B in this list.
        # This is due to how the static linker operates, it will resolve symbols
        # from the first package to the last.
        self.cpp_info.libs.extend(
            [
                "simulation",
                "mktaccess",
                "histmd",
                "mktdata",
                "order_entry",
                "risk",
                "productdb",
                "product_repository",
                "zcap",
                "net",
                "base",
                "utils",
                "zstream",
                "protos",
                "simulation",
            ]
        )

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
