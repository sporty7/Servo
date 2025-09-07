#!/bin/bash

function SRbuild() {
    cd &&
    cd servo &&
    rm -rf build
}

function SRCmake() {
    cd &&
    cd servo &&
    mkdir build &&
    cd build &&
    cmake .. &&
    make
}

function SRrun() {
    cd &&
    cd servo/build &&
    sudo ./servo
}

function runServo() {
    SRbuild && SRCmake && SRrun
}