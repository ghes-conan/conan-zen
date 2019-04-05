from conans import ConanFile, CMake, tools


class ZenConan(ConanFile):
    name = "zen"
    version = "0.3.0"
    url = "http://github.vaticlabs.net/sandeep/conan-zen"
    homepage = "http://github.vaticlabs.net/vatic/zen"
    settings = "os", "compiler", "build_type", "arch"
    generators = "cmake"
    license = "vatic"
    description = "Fast infrastructure lib of Vatic"
    requires = (
        "yaml-cpp/0.6.2@bincrafters/stable",
        "abseil/20180600@bincrafters/stable",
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
        "yaml-cpp/0.6.2@bincrafters/stable",
        "gtest/1.8.1@bincrafters/stable",
        "fmt/5.3.0@bincrafters/stable",
        "abseil/20180600@bincrafters/stable",
        "range-v3/0.4.0@ericniebler/stable",
    )
    options = {"fPIC": [True, False]}
    default_options = {"fPIC": False}

    def source(self):
        self.run("git clone git@github.vaticlabs.net:vatic/zen.git")
        self.run("cd zen && git checkout v{}".format(self.version))

    # https://docs.conan.io/en/latest/howtos/cmake_install.html#reuse-cmake-install
    def _configure_cmake(self):
        cmake = CMake(self)
        if self.options["fPIC"]:
            cmake.definitions["CMAKE_POSITION_INDEPENDENT_CODE"] = True

        cmake.configure(source_folder="zen")
        return cmake

    def build(self):
        cmake = self._configure_cmake()
        cmake.build(target="zclient")

    def package(self):
        cmake = self._configure_cmake()
        cmake.install()

    def package_info(self):
        # add start-group, end-group so that linker doesn't have to care about
        # the ordering in which we are linking our archives
        self.cpp_info.libs = ["-Wl,--start-group"]
        libs = tools.collect_libs(self)
        libs.remove("zclient")

        # zclient needs to be linked against whole archive
        self.cpp_info.libs.extend(["-Wl,--whole-archive"])
        self.cpp_info.libs.extend(["zclient"])
        self.cpp_info.libs.extend(["-Wl,--no-whole-archive"])
        self.cpp_info.libs.extend(libs)

        self.cpp_info.libs.extend(["-Wl,--end-group"])

        # add other libs that we depend on
        self.cpp_info.libs.append("pcap")
        self.cpp_info.libs.append("pthread")
        self.cpp_info.libs.append("rt")
