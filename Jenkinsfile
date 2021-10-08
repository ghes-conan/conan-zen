pipeline {
	agent {
    kubernetes {
      label 'conan-zen-builder'
      yamlFile 'jenkins_launcher.yaml'
    }
  }
  environment {
    ZBUILD_IMAGE = 'none'
  }
	stages {
    stage ('Fan out builds') {
      parallel {
        stage ('gcc11 release 3.9.1') {
          agent {
            kubernetes {
              label 'conan-zen-builder-gcc-release'
              yamlFile 'jenkins_pod_def.yaml'
            }
          }
          stages {
            stage ('set up credentials') {
                steps {
                  container('docker') {
                    setup_ssh()
                }
              }
            }
            stage ('build') {
              steps {
                sh """
                """
                container('docker') {
                  mybuild("gcc11", "Release")
                }
              }
            }
          }
        }
        stage ('gcc11 debug 3.9.1') {
          agent {
            kubernetes {
              label 'conan-zen-builder-gcc-debug'
              yamlFile 'jenkins_pod_def.yaml'
            }
          }
          stages {
            stage ('set up credentials') {
                steps {
                  container('docker') {
                    setup_ssh()
                }
              }
            }
            stage ('build') {
              steps {
                sh """
                """
                container('docker') {
                  mybuild("gcc11", "Debug")
                }
              }
            }
          }
        }
        stage ('gcc9 release 3.9.1') {
          agent {
            kubernetes {
              label 'conan-zen-builder-gcc-release'
              yamlFile 'jenkins_pod_def.yaml'
            }
          }
          stages {
            stage ('set up credentials') {
                steps {
                  container('docker') {
                    setup_ssh()
                }
              }
            }
            stage ('build') {
              steps {
                sh """
                """
                container('docker') {
                  mybuild("gcc9", "Release")
                }
              }
            }
          }
        }
        stage ('gcc9 debug 3.9.1') {
          agent {
            kubernetes {
              label 'conan-zen-builder-gcc-debug'
              yamlFile 'jenkins_pod_def.yaml'
            }
          }
          stages {
            stage ('set up credentials') {
                steps {
                  container('docker') {
                    setup_ssh()
                }
              }
            }
            stage ('build') {
              steps {
                sh """
                """
                container('docker') {
                  mybuild("gcc9", "Debug")
                }
              }
            }
          }
        }
        stage ('clang release 3.9.1') {
          agent {
            kubernetes {
              label 'conan-zen-builder-clang-release'
              yamlFile 'jenkins_pod_def.yaml'
            }
          }
          stages {
            stage ('set up credentials') {
                steps {
                  container('docker') {
                    setup_ssh()
                }
              }
            }
            stage ('build') {
              steps {
                sh """
                """
                container('docker') {
                  mybuild("clang", "Release")
                }
              }
            }
          }
        }
        stage ('clang debug 3.9.1') {
          agent {
            kubernetes {
              label 'conan-zen-builder-clang-debug'
              yamlFile 'jenkins_pod_def.yaml'
            }
          }
          stages {
            stage ('set up credentials') {
                steps {
                  container('docker') {
                    setup_ssh()
                }
              }
            }
            stage ('build') {
              steps {
                sh """
                """
                container('docker') {
                  mybuild("clang", "Debug")
                }
              }
            }
          }
        }

        stage ('gcc11 release 3.17.1') {
          agent {
            kubernetes {
              label 'conan-zen-builder-gcc-release'
              yamlFile 'jenkins_pod_def.yaml'
            }
          }
          stages {
            stage ('set up credentials') {
                steps {
                  container('docker') {
                    setup_ssh()
                }
              }
            }
            stage ('build') {
              steps {
                sh """
                """
                container('docker') {
                  mybuild("gcc11", "Release")
                }
              }
            }
          }
        }
        stage ('gcc11 debug 3.17.1') {
          agent {
            kubernetes {
              label 'conan-zen-builder-gcc-debug'
              yamlFile 'jenkins_pod_def.yaml'
            }
          }
          stages {
            stage ('set up credentials') {
                steps {
                  container('docker') {
                    setup_ssh()
                }
              }
            }
            stage ('build') {
              steps {
                sh """
                """
                container('docker') {
                  mybuild("gcc11", "Debug")
                }
              }
            }
          }
        }
        stage ('gcc9 release 3.17.1') {
          agent {
            kubernetes {
              label 'conan-zen-builder-gcc-release'
              yamlFile 'jenkins_pod_def.yaml'
            }
          }
          stages {
            stage ('set up credentials') {
                steps {
                  container('docker') {
                    setup_ssh()
                }
              }
            }
            stage ('build') {
              steps {
                sh """
                """
                container('docker') {
                  mybuild("gcc9", "Release")
                }
              }
            }
          }
        }
        stage ('gcc9 debug 3.17.1') {
          agent {
            kubernetes {
              label 'conan-zen-builder-gcc-debug'
              yamlFile 'jenkins_pod_def.yaml'
            }
          }
          stages {
            stage ('set up credentials') {
                steps {
                  container('docker') {
                    setup_ssh()
                }
              }
            }
            stage ('build') {
              steps {
                sh """
                """
                container('docker') {
                  mybuild("gcc9", "Debug")
                }
              }
            }
          }
        }
        stage ('clang release 3.17.1') {
          agent {
            kubernetes {
              label 'conan-zen-builder-clang-release'
              yamlFile 'jenkins_pod_def.yaml'
            }
          }
          stages {
            stage ('set up credentials') {
                steps {
                  container('docker') {
                    setup_ssh()
                }
              }
            }
            stage ('build') {
              steps {
                sh """
                """
                container('docker') {
                  mybuild("clang", "Release")
                }
              }
            }
          }
        }
        stage ('clang debug 3.17.1') {
          agent {
            kubernetes {
              label 'conan-zen-builder-clang-debug'
              yamlFile 'jenkins_pod_def.yaml'
            }
          }
          stages {
            stage ('set up credentials') {
                steps {
                  container('docker') {
                    setup_ssh()
                }
              }
            }
            stage ('build') {
              steps {
                sh """
                """
                container('docker') {
                  mybuild("clang", "Debug")
                }
              }
            }
          }
        }
      }
    }
  }
}

void mybuild(String profile, String build_type) {
  def branch_name = "${BRANCH_NAME}"
  def build_only = branch_name.startsWith("PR-") ? 1 : 0

  sh """
  export PATH=/root/.zbuild:$PATH
  source /root/.venvs/infra/bin/activate
  ./build_variant.sh ${profile} ${build_type} ${build_only}
  """
}

void setup_ssh() {
sh """
                  mkdir -p ~/.ssh
                  ssh-keyscan github.vaticlabs.net >> ~/.ssh/known_hosts
    echo "-----BEGIN RSA PRIVATE KEY-----
MIIEowIBAAKCAQEA6qHYN0dBD70dABYv7RNXib+fnLUskgiUEj1c9XNsxSLLGfHF
kKcXx4fUqJWvkbIX8I0qPJKEZki8qjObYAdb9n8hhc+gB5EmU+Wu8sba4J4xGQBw
mfrahMoyT3m2fhUQaHa1N2xnBSEXqtgn2RR+Uz4as4Z1wgFOOfSk27G35ff7KnN9
y/IA3FtFtf0FBqO8CzAvd84/mmGrac2NaJPOT8UzgAojU7LlDOGxFT/vriKh9W2m
XEV1yt+cn5XWETW5Vhkm0pOo7in8Cqo5htiTM2x2+zQV/v5Y1Oo6DdgJgYS8gDki
n3EAx/JUuCnhuwFZ36qa2JSD8eo1NAvMI5Eo8wIBIwKCAQEAz9EtOEZs02z8bcqC
OGGWrTSx8TLBE6EysRHHXQ52SDTChLGRuqKgCH+fGPmbgQt0ShahwJ8HjctlRkr3
VQ3VHCd1doSyT9hVJbzOJ3ztv6IOOrc/KUvmHdeo506LsYBe/XB0ns26VQANpfKm
83iNJShgyuTOsyW6UJbbKPx+T1ZJifphGUf/HvBoAPRmTHyB/krOprdT1h23l4og
XLdX02S2Uxrw2iOOah3NLBVI4hVe+CAOfUsz3FNCkOctIXoy7gZBSpOZ9APEFIAS
4hIq2lU8oeg7p/ozkyRkz3Kd9bKVwgInSaIi+Mg5lvvOxydBaa2LmefCOYgQ+KD6
RdW6MwKBgQD4EAJPNcRqII85EgJAU0KaM90NkMzHVoW0t+/1zu0gAZF/sl/QKfK4
kPBRkQmU5UiI4HHhU49GzXJsgr5vnSFQbZ3+KXc1xfvt/8W/Y5ZF3IjWul3zzof/
c+nkfXH1dfd3V3uOPNNKiO9tc7yL7Pms6NYcCmrKgBioSooKz7c43QKBgQDyI9Jd
3LtFJUDAgd6TRD/p6cTdv2xLKNMvq+8P9ypC46k4iJxshgukd781zk/fNPOEkXy8
7t0l/GoF/V7IJP4OX99zlvnuoREHXxoSPMqxmjDPaQF7vSIOohlPGcvl1R57C6Jf
xSi4DVqmPx983KnOd0Ia/13eKJsGI2CmwvDkDwKBgQC/XM6U4FWw9Iu+T7iYBbcJ
PfOrYRMALM2LaVK2Tyv0HneOZQgVnLPtdx/J5OoiZ7ucymZ6n4vI56FpprAqN2LX
pQTaArsMOaUWr14Iq+j0EIbRiHRc/mjpoo/cJkH33qj1qeL4spReEd1Fzk+fJIYX
rE1mFqonL53+Kt+Ert3MxwKBgHWcXt0iEdEguQ0L4SL1Q52ALGu0v5I4ZpN/ZXzI
gj2/CQzUo7+u0nR0rVSmCYmsAUBj7CFA0dCfLC7Lhc7tZXSyOVVmlqcbCEVotORJ
acP6b3qvWH3uJnwi2RfKs35C8Yw42da+2UN0M1gQB/rRlE5XLryn68OtUpyU1yxt
UG7FAoGBAKZ38jR7q1PG5tilyw53kexXEI+BrYsD4J0hbWjB1gauQ2Ju0F4Aji4/
I36rW+Qn8iqZppDwjRBU51JtQJ4YHPplaL+fsW4ORlz3fxVyNdg7dWJamYt36Erk
6kCZpoENhLmTKQOOeXSRXM2Yt59HVm9M4GSQ3ZAKNooagpXP2kjZ
-----END RSA PRIVATE KEY-----" > ~/.ssh/id_rsa
    echo "ssh-rsa AAAAB3NzaC1yc2EAAAABIwAAAQEA6qHYN0dBD70dABYv7RNXib+fnLUskgiUEj1c9XNsxSLLGfHFkKcXx4fUqJWvkbIX8I0qPJKEZki8qjObYAdb9n8hhc+gB5EmU+Wu8sba4J4xGQBwmfrahMoyT3m2fhUQaHa1N2xnBSEXqtgn2RR+Uz4as4Z1wgFOOfSk27G35ff7KnN9y/IA3FtFtf0FBqO8CzAvd84/mmGrac2NaJPOT8UzgAojU7LlDOGxFT/vriKh9W2mXEV1yt+cn5XWETW5Vhkm0pOo7in8Cqo5htiTM2x2+zQV/v5Y1Oo6DdgJgYS8gDkin3EAx/JUuCnhuwFZ36qa2JSD8eo1NAvMI5Eo8w== jenkins@build1.sfo01.vaticlabs.net" > ~/.ssh/id_rsa.pub
    chmod 600 ~/.ssh/id_rsa
    chmod 644 ~/.ssh/id_rsa.pub
                  """
}
