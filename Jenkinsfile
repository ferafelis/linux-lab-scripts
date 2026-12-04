pipeline {
    agent {
    label 'built-in'
}
    environment {
        PACKAGE_NAME = 'count-files'
        PACKAGE_VERSION = '2.0'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                sh 'ls -la'
            }
        }

        stage('Test Script') {
            steps {
                sh 'bash -n count_files.sh'
                sh 'bash tests/test_count_files.sh'
            }
        }
        stage('Static Analysis') {
            agent {
                docker {
                    image 'ubuntu:24.04'
                    args '-u root'
                    reuseNode true
                }
            }
            steps {
                sh '''
                    apt-get update
                    apt-get install -y shellcheck
                    shellcheck count_files.sh tests/test_count_files.sh

                   '''
            }
       }
        stage('Build Packages') {
            parallel {
                stage('Build RPM') {
                    agent {
                        docker {
                            image 'fedora:latest'
                            args '-u root'
                            reuseNode true
                        }
                    }
                    steps {
                        sh '''
                            dnf install -y rpm-build tar gzip
                            mkdir -p "$HOME/rpmbuild"/{BUILD,BUILDROOT,RPMS,SOURCES,SPECS,SRPMS}
                            mkdir -p build/rpm/SOURCES/count-files-2.0
                            mkdir -p packages/rpm

                            cp count_files.sh count-files.conf count_files.1 \
                                build/rpm/SOURCES/count-files-2.0/
                            tar -czf build/rpm/count-files-2.0.tar.gz \
                                -C build/rpm/SOURCES count-files-2.0
                            cp build/rpm/count-files-2.0.tar.gz \
                                "$HOME/rpmbuild/SOURCES/"
                            cp packaging/rpm/count-files.spec \
                                "$HOME/rpmbuild/SPECS/"
                            rpmbuild -ba "$HOME/rpmbuild/SPECS/count-files.spec"
                            cp "$HOME/rpmbuild/RPMS/noarch/"*.rpm packages/rpm/
                            ls -lh packages/rpm/
                        '''
                    }
                }

                stage('Build DEB') {
                    agent {
                        docker {
                            image 'ubuntu:latest'
                            args '-u root'
                            reuseNode true
                        }
                    }
                    steps {
                        sh '''
                            apt-get update
                            apt-get install -y build-essential debhelper devscripts fakeroot dpkg-dev
                            mkdir -p build/deb/count-files-2.0
                            mkdir -p packages/deb
                            cp count_files.sh build/deb/count-files-2.0/count_files
                            cp count-files.conf count_files.1 build/deb/count-files-2.0/
                            cp -r packaging/deb/debian build/deb/count-files-2.0/
                            cd build/deb/count-files-2.0
                            dpkg-buildpackage -us -uc -b
                            cp ../*.deb "$WORKSPACE/packages/deb/"
                            ls -lh "$WORKSPACE/packages/deb/"
                        '''
                    }
                }
            }
        }

        stage('Collect Packages') {
            agent {
                docker {
                    image 'ubuntu:24.04'
                    args '-u root'
                    reuseNode true
                }
            }
            steps {
                sh '''
                    mkdir -p packages

                    cp packages/rpm/*.rpm packages/
                    cp packages/deb/*.deb packages/

                    ls -lh packages/
                '''
            }
        }

        stage('Test RPM Installation') {
            agent {
                docker {
                    image 'oraclelinux:8'
                    args '-u root'
                    reuseNode true
                }
            }
            steps {
                sh '''
                    ls -lh "$WORKSPACE"/packages/*.rpm
                    rpm -ivh "$WORKSPACE"/packages/count-files-2.0-1*.noarch.rpm
                    rpm -q count-files
                    TEST_DIR=$(mktemp -d)
                    trap 'rm -rf "$TEST_DIR"' EXIT
                    touch "$TEST_DIR/file1.txt"
                    touch "$TEST_DIR/file2.txt"
                    touch "$TEST_DIR/file3.pdf"
                    OUTPUT=$(printf 'txt\\n' | count_files "$TEST_DIR")
                    echo "$OUTPUT" | grep -F \
                        "Файли з розширенням .txt (включно з піддиректоріями): 2"
                '''
            }
        }

        stage('Test DEB Installation') {
            agent {
                docker {
                    image 'ubuntu:latest'
                    args '-u root'
                    reuseNode true
                }
            }
            steps {
                sh '''
                    ls -lh "$WORKSPACE"/packages/*.deb
                    dpkg -i "$WORKSPACE"/packages/count-files_2.0*.deb
                    dpkg -s count-files
                    TEST_DIR=$(mktemp -d)
                    trap 'rm -rf "$TEST_DIR"' EXIT
                    touch "$TEST_DIR/file1.txt"
                    touch "$TEST_DIR/file2.txt"
                    touch "$TEST_DIR/file3.pdf"
                    OUTPUT=$(printf 'txt\\n' | count_files "$TEST_DIR")
                    echo "$OUTPUT" | grep -F \
                        "Файли з розширенням .txt (включно з піддиректоріями): 2"

                '''
            }
        }

        stage('Fix Workspace Permissions') {
            agent {
                docker {
                    image 'ubuntu:24.04'
                    args '-u root'
                    reuseNode true
                }
            }
            steps {
                sh '''
                    chown -R 1000:1000 "$WORKSPACE"
                '''
            }
        }
    }

    post {
    success {
        archiveArtifacts artifacts: 'packages/*.rpm,packages/*.deb',
                         fingerprint: true

        echo 'Build completed successfully!'

        emailext(
            subject: "SUCCESS: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
            body: """Build succeeded.

Job: ${env.JOB_NAME}
Build: #${env.BUILD_NUMBER}
URL: ${env.BUILD_URL}""",
            to: 'lazarenkoanna001@gmail.com'
        )
    }

    failure {
        echo 'Build failed!'

        emailext(
            subject: "FAILURE: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
            body: """Build failed.

Job: ${env.JOB_NAME}
Build: #${env.BUILD_NUMBER}
URL: ${env.BUILD_URL}""",
            to: 'lazarenkoanna001@gmail.com'
        )
    }

    cleanup {
        cleanWs()
    }
}
}
