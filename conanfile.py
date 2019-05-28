from conans import ConanFile, CMake, tools


class ZenConan(ConanFile):
    name = "zen"
    version = "0.12.0"
    url = "http://github.vaticlabs.net/sandeep/conan-zen"
    homepage = "http://github.vaticlabs.net/vatic/zen"
    settings = "os", "compiler", "build_type", "arch"
    generators = ("cmake", "cmake_paths")
    license = "vatic"
    description = "Fast infrastructure lib of Vatic"
    requires = (
        "yaml-cpp/0.6.2@bincrafters/stable",
        "abseil/20190523@vatic/stable",
        "vaticapis/1.0.0@vatic/testing",
        "zlib/1.2.11@conan/stable"
    )
    build_requires = (
        "boost_hana/1.69.0@bincrafters/stable",
        "boost_program_options/1.69.0@bincrafters/stable",
        "boost_filesystem/1.69.0@bincrafters/stable",
        "boost_lexical_cast/1.69.0@bincrafters/stable",
        "boost_interprocess/1.69.0@bincrafters/stable",
        "boost_process/1.69.0@bincrafters/stable",
        "boost_endian/1.69.0@bincrafters/stable",
        "boost_circular_buffer/1.69.0@bincrafters/stable",
        "cmake_findboost_modular/1.69.0@bincrafters/stable",
        "gtest/1.8.1@bincrafters/stable",
        "fmt/5.3.0@bincrafters/stable",
        "range-v3/0.4.0@ericniebler/stable",
        "jsonformoderncpp/3.6.1@vthiery/stable",
        "OpenSSL/1.1.1@vatic/stable",
        "zlib/1.2.11@conan/stable"
    )
    options = {"fPIC": [True, False]}
    default_options = {"fPIC": False}

    def source(self):
        #self.run("git clone git@github.vaticlabs.net:vatic/zen.git")
        self.run("cp -R /home/anthony/workspace/zen zen")
        #self.run("cd zen && git checkout cmake")
        #self.run("cd zen && git checkout v{}".format(self.version))

    # https://docs.conan.io/en/latest/howtos/cmake_install.html#reuse-cmake-install
    def _configure_cmake(self, install=False):
        cmake = CMake(self)
        cmake.definitions["ZEN_CONAN_RELEASE"] = True
        if install:
            cmake.definitions["ZEN_LITE_RELEASE"] = True
        if self.options["fPIC"]:
            cmake.definitions["CMAKE_POSITION_INDEPENDENT_CODE"] = True

        cmake.configure(source_folder="zen")
        return cmake

    def build(self):
        cmake = self._configure_cmake()
        cmake.build(target='zclient')

    def package(self):
        cmake = self._configure_cmake(install=True)
        cmake.install()

    def package_info(self):
        # hard code the ordering
        self.cpp_info.libs.extend(["-Wl,--whole-archive"])
        self.cpp_info.libs.extend(["zclient"])
        self.cpp_info.libs.extend(["-Wl,--no-whole-archive"])
        self.cpp_info.libs.extend(["mktaccess", "net", "fdk", "base", "utils"])

        # add other libs that we depend on
        self.cpp_info.libs.append("pcap")
        self.cpp_info.libs.append("z")
        self.cpp_info.libs.append("pthread")
        self.cpp_info.libs.append("rt")
