from conans import ConanFile, CMake
import zen_meta


class ZenConan(ConanFile):
    name = zen_meta.name
    version = zen_meta.version
    url = "http://github.vaticlabs.net/sandeep/conan-zen"
    homepage = "http://github.vaticlabs.net/vatic/zen"
    settings = "os", "compiler", "build_type", "arch"
    generators = ("cmake", "cmake_find_package", "cmake_paths")
    license = "vatic"
    description = "Fast infrastructure lib of Vatic"
    exports = ["zen_meta.py"]
    requires = (
        "boost/1.77.0",
        "fmt/8.0.1",
        "nlohmann_json/3.10.2",
        "OpenSSL/1.1.1@vatic/stable",
        "range-v3/0.4.0@ericniebler/stable",
        "yaml-cpp/0.7.0",
        "zlib/1.2.11",
        "grpc/1.39.1",
        "google-cloud-cpp/1.30.1",
        "sole/1.1.0@vatic/stable",
        "ms-gsl/3.1.0",
        "benchmark/1.5.5",
        "libpqxx/6.4.5@bincrafters/stable",
        "verilator/4.022@vatic/stable",
        "Papi/5.7.0@vatic/stable",
        "parallel-hashmap/1.33"
    )
    build_requires = (
        "gtest/cci.20210126"
    )
    options = {"fPIC": [True, False], "proto": ["3.17.1"]}
    default_options = {"fPIC": True, "proto": "3.17.1"}

    def configure(self):
        self.options["vaticapis"].proto = self.options.proto

    def source(self):
        self.run("GIT_LFS_SKIP_SMUDGE=1 git clone git@github.vaticlabs.net:vatic/zen.git")
        self.run("cd zen && git checkout gcc11_2_build".format(self.version))

    # https://docs.conan.io/en/latest/howtos/cmake_install.html#reuse-cmake-install
    def _configure_cmake(self):
        cmake = CMake(self)
        cmake.definitions["ZEN_CONAN_RELEASE"] = 1
        if self.options.fPIC:
            cmake.definitions["CMAKE_POSITION_INDEPENDENT_CODE"] = True

        cmake.configure(source_folder="zen")
        return cmake

    def requirements(self):
        self.requires.add("vaticapis/26.7.0@vatic/stable")

    def build(self):
        cmake = self._configure_cmake()
        cmake.build(target="mktaccess")

    def package(self):
        cmake = self._configure_cmake()
        cmake.install()

    # https://github.com/conan-io/conan/issues/3792
    def package_id(self):
        self.info.requires.remove("vaticapis")

    def package_info(self):
        self.cpp_info.libs.extend(["mktaccess", "zcap", "net", "fdk", "base", "utils", "zstream"])

        # add other libs that we depend on
        self.cpp_info.libs.append("pcap")
        self.cpp_info.libs.append("z")
        self.cpp_info.libs.append("pthread")
        self.cpp_info.libs.append("cgroup")
        self.cpp_info.libs.append("atomic")
        self.cpp_info.libs.append("rt")
