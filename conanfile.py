from conans import ConanFile, CMake


class ZenConan(ConanFile):
    name = "zen"
    version = "0.8.1"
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
        "jsonformoderncpp/3.6.1@vthiery/stable",
    )
    options = {"fPIC": [True, False]}
    default_options = {"fPIC": False}

    def source(self):
        self.run("git clone git@github.vaticlabs.net:vatic/zen.git")
        self.run("cd zen && git checkout v{}".format(self.version))
        # self.run("cd zen && git checkout master")

    # https://docs.conan.io/en/latest/howtos/cmake_install.html#reuse-cmake-install
    def _configure_cmake(self):
        cmake = CMake(self)
        if self.options["fPIC"]:
            cmake.definitions["CMAKE_POSITION_INDEPENDENT_CODE"] = True

        cmake.configure(source_folder="zen")
        return cmake

    def build(self):
        cmake = self._configure_cmake()
        targets = (
            "utils",
            "base",
            "fdk",
            "mktaccess",
            "zclient",
            "cme_vgateserver",
            "zen-cme-top-price-service",
            "zen-md-book",
            "zen-top-price",
            "zen-oe-watcher",
            "zen-mdp3-printer",
            "zen-order-sender",
            "zfeedserver",
            "zen-product-viewer",
        )
        for target in targets:
            cmake.build(target=target)

    def package(self):
        cmake = self._configure_cmake()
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
