from conans import ConanFile, CMake
import zen_meta


class ZenConan(ConanFile):
    name = zen_meta.name
    version = zen_meta.version
    url = "http://github.vaticlabs.net/sandeep/conan-zen"
    homepage = "http://github.vaticlabs.net/vatic/zen"
    settings = "os", "compiler", "build_type", "arch"
    generators = ("cmake", "cmake_paths")
    license = "vatic"
    description = "Fast infrastructure lib of Vatic"
    exports = ["zen_meta.py"]
    requires = (
        "boost/1.69.0@vatic/stable",
        "fmt/5.3.0@bincrafters/stable",
        "jsonformoderncpp/3.6.1@vthiery/stable",
        "OpenSSL/1.1.1@vatic/stable",
        "range-v3/0.4.0@ericniebler/stable",
        "vaticapis/25.15.0@vatic/testing",
        "yaml-cpp/0.6.2@bincrafters/stable",
        "zlib/1.2.11@conan/stable",
        "google_cloud_cpp/0.21.1@vatic/stable",
        "sole/1.1.0@vatic/stable",
        "ms-gsl/3.0.0@vatic/testing",
        "google_benchmark/1.4.1@vatic/testing",
        "libpqxx/6.4.5@bincrafters/stable",
        "verilator/4.022@vatic/stable",
        "Papi/5.7.0@vatic/stable",
        "parallel-hashmap/1.32",
    )
    build_requires = (
        "gtest/1.8.1@bincrafters/stable",
    )
    options = {"fPIC": [True, False]}
    default_options = {"fPIC": False}

    def configure(self):
        self.options["vaticapis"].proto = "3.9.1"

    def source(self):
        self.run("GIT_LFS_SKIP_SMUDGE=1 git clone git@github.vaticlabs.net:vatic/zen.git")
        self.run("cd zen && git checkout include-fix")
        # self.run("cd zen && git checkout v{}".format(self.version))

    # https://docs.conan.io/en/latest/howtos/cmake_install.html#reuse-cmake-install
    def _configure_cmake(self):
        cmake = CMake(self)
        cmake.definitions["ZEN_CONAN_RELEASE"] = 1
        if self.options["fPIC"]:
            cmake.definitions["CMAKE_POSITION_INDEPENDENT_CODE"] = True

        cmake.configure(source_folder="zen")
        return cmake

    def requirements(self):
        self.requires.add("vaticapis/25.15.0@vatic/testing")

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
