#!/usr/bin/env bash

set -e
set -u

image=${ZBUILD_IMAGE:-gcr.io/dmz-vaticlabs-com/jenkins/conan-builder:7-latest}

zbuild="../zbuild/zbuild --image ${image}"

name=$(python -c "import zen_meta; print(zen_meta.name)")
version=$(python -c "import zen_meta; print(zen_meta.version)")

user="vatic"
channel="testing"

package="${name}/${version}@${user}/${channel}"

echo "Going to build and upload ${package}"

${zbuild} "conan user -c"
${zbuild} "conan user -r=conan-vatic -p vatic devtools"
${zbuild} "rm -rf ~/.conan/data/zen"
${zbuild} "conan create . ${user}/${channel} --profile=gcc -s build_type=Release --build missing --build ${package}" && echo "GCC release done"
# ${zbuild} "conan create . ${user}/${channel} --profile=gcc -s build_type=Debug --build missing --build ${package}" &&  echo "GCC debug done"
# ${zbuild} "conan create . ${user}/${channel} --profile=default -s build_type=Release --build missing --build ${package}" && echo "GCC9 release done"
# ${zbuild} "conan create . ${user}/${channel} --profile=default -s build_type=Debug --build missing --build ${package}" && echo "GCC9 debug done"
# ${zbuild} "CC=/opt/vatic/bin/clang CXX=/opt/vatic/bin/clang++ conan create . ${user}/${channel} --profile=clang -s build_type=Debug --build missing --build ${package}" \
#   && echo "clang release done"
# ${zbuild} "CC=/opt/vatic/bin/clang CXX=/opt/vatic/bin/clang++ conan create . ${user}/${channel} --profile=clang  -s build_type=Release --build missing --build ${package}" \
#   && echo "clang debug done"
${zbuild} "conan search ${package}"
# ${zbuild} "conan upload -r=conan-vatic --all ${package}"
