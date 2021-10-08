#!/usr/bin/env bash

set -e
set -u

image=${ZBUILD_IMAGE:-gcr.io/dmz-vaticlabs-com/jenkins/conan-builder:7-latest}

zbuild="zbuild --image ${image}"

name=$(python -c "import zen_meta; print(zen_meta.name)")
version=$(python -c "import zen_meta; print(zen_meta.version)")

user="vatic"
channel="testing"

package="${name}/${version}@${user}/${channel}"

echo "Going to build and upload ${package}"

# these are required to build position independent archives in zen
deps=(zen crc32c google_cloud_cpp vaticapis)
options=""
for d in ${deps[@]}; do
  options+=" -o "
  options+="${d}:fPIC=True"
done

${zbuild} "conan user -c"
${zbuild} "conan user -r=conan-vatic -p vatic devtools"
${zbuild} "rm -rf ~/.conan/data/zen"

# proto 3.17.1
version="3.17.1"
${zbuild} "enable_gcc9 && conan create . ${user}/${channel} --profile=gcc9 -o proto=${version} -s build_type=Release --build missing --build ${package} ${options}" && echo "GCC release done"
${zbuild} "enable_gcc9 && conan create . ${user}/${channel} --profile=gcc9 -o proto=${version} -s build_type=Debug --build missing --build ${package} ${options}" &&  echo "GCC debug done"
${zbuild} "enable_gcc11 && conan create . ${user}/${channel} --profile=gcc11 -o proto=${version} -s build_type=Release --build missing --build ${package} ${options}" && echo "GCC9 release done"
${zbuild} "enable_gcc11 && conan create . ${user}/${channel} --profile=gcc11 -o proto=${version} -s build_type=Debug --build missing --build ${package} ${options}" && echo "GCC9 debug done"
${zbuild} "enable_clang && conan create . ${user}/${channel} --profile=clang -o proto=${version} -s build_type=Debug --build missing --build ${package} ${options}" \
  && echo "clang debug done"
${zbuild} "enable_clang && conan create . ${user}/${channel} --profile=clang  -o proto=${version} -s build_type=Release --build missing --build ${package} ${options}" \
  && echo "clang release done"

${zbuild} "conan search ${package}"
${zbuild} "conan upload -r=conan-vatic --all ${package}"
