#!/usr/bin/env bash

set -e
set -u

image=${ZBUILD_IMAGE:-gcr.io/dmz-vaticlabs-com/jenkins/conan-builder:7-latest}

zbuild_dir=$(dirname $(which zbuild))
. ${zbuild_dir}/scripts/setup.sh

zbuild="zbuild --image ${image}"

name=$(python -c "import zen_meta; print(zen_meta.name)")
version=$(python -c "import zen_meta; print(zen_meta.version)")

user="vatic"
channel="testing"

package="${name}/${version}@${user}/${channel}"

echo "Going to build and upload ${package}"

profile=$1
build_type=$2
build_only=$3

# these are required to build position independent archives in zen
deps=(zen crc32c google_cloud_cpp_common google_cloud_cpp vaticapis)
options=""
for d in ${deps[@]}; do
  options+=" -o "
  options+="${d}:fPIC=True"
done

proto="3.17.1"

${zbuild} "conan user -c"
${zbuild} "conan user -r=conan-vatic -p vatic devtools"
${zbuild} "rm -rf ~/.conan/data/zen"
${zbuild} "enable_${profile} && conan create . ${user}/${channel} --profile=${profile} -o proto=${proto} -s build_type=${build_type} --build missing --build ${package}"
${zbuild} "enable_${profile} && conan create . ${user}/${channel} --profile=${profile} -o proto=${proto} -s build_type=${build_type} --build missing --build ${package} ${options}"
${zbuild} "conan search ${package}"
echo "build_only=${build_only}"
${zbuild} "if [ ${build_only} == 1 ]; then :; else conan upload --force -r=conan-vatic --all ${package}; fi"
