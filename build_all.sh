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
deps=(zen crc32c google_cloud_cpp_common google_cloud_cpp vaticapis)
options=""
for d in ${deps[@]}; do
  options+=" -o "
  options+="${d}:fPIC=True"
done

${zbuild} "conan user -c"
${zbuild} "conan user -r=conan-vatic -p vatic devtools"
${zbuild} "rm -rf ~/.conan/data/${name}/${version}/${user}/${channel}"
${zbuild} "conan config install conan"
${zbuild} "conan create . ${user}/${channel} --profile=zen-gcc -s build_type=Release --build missing --build ${package} ${options}" && echo "gcc release done"
${zbuild} "conan create . ${user}/${channel} --profile=zen-gcc -s build_type=Debug --build missing --build ${package} ${options}" &&  echo "gcc debug done"
${zbuild} "conan create . ${user}/${channel} --profile=zen-clang -s build_type=Release --build missing --build ${package} ${options}" && echo "clang release done"
${zbuild} "conan create . ${user}/${channel} --profile=zen-clang -s build_type=Debug --build missing --build ${package} ${options}" && echo "clang debug done"
${zbuild} "conan search ${package}"
${zbuild} "conan upload -r=conan-vatic --all ${package}"
