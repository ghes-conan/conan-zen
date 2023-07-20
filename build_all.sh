#!/usr/bin/env bash

set -e
set -u

image=${ZBUILD_IMAGE:-gcr.io/dmz-vaticlabs-com/jenkins/conan-builder-zen:7-latest}

zbuild="zbuild --image ${image}"

name=$(python -c "import zen_meta; print(zen_meta.name)")
version=$(python -c "import zen_meta; print(zen_meta.version)")

user="vatic"
channel="stable"

package="${name}/${version}@${user}/${channel}"

echo "Going to build and upload ${package}"

${zbuild} "conan user -c"
${zbuild} "conan user -r=conan-vatic -p vatic devtools"
${zbuild} "rm -rf ~/.conan/data/zen"

${zbuild} "enable_gcc11 && conan create . ${user}/${channel} --profile=gcc11 -o zen_conan_profile=gcc11 -s build_type=Release --build missing --build ${package}" && echo "GCC11 release done"
${zbuild} "enable_clang && conan create . ${user}/${channel} --profile=clang -o zen_conan_profile=clang -s build_type=Release --build missing --build ${package}" \
  && echo "clang release done"

${zbuild} "conan search ${package}"
${zbuild} "conan upload -r=conan-vatic --all ${package}"
