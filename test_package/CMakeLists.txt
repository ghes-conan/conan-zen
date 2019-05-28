cmake_minimum_required(VERSION 2.8.12)
project(ZenTest CXX)

set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

include(${CMAKE_BINARY_DIR}/conanbuildinfo.cmake)
include(${CMAKE_BINARY_DIR}/conan_paths.cmake)
conan_basic_setup(TARGETS)

include(GNUInstallDirs)

# trader.cpp
add_executable(trader trader_main.cpp)
target_compile_features(trader PUBLIC cxx_std_17)
set_target_properties(trader PROPERTIES OUTPUT_NAME "trader")

find_package(Zen CONFIG REQUIRED)

target_link_libraries(trader PRIVATE
  -Wl,--whole-archive Zen::zclient -Wl,--no-whole-archive
)

file(COPY ${CMAKE_CURRENT_SOURCE_DIR}/product_cfg.yaml
       DESTINATION ${CMAKE_CURRENT_BINARY_DIR})

file(COPY ${CMAKE_CURRENT_SOURCE_DIR}/config_sim.yaml
       DESTINATION ${CMAKE_CURRENT_BINARY_DIR})
