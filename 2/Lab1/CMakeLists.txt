cmake_minimum_required(VERSION 3.16)
project(HelloConsole LANGUAGES CXX)
set(CMAKE_CXX_STANDARD 11)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
add_executable(HelloConsole main.cpp)

if(WIN32)
    target_compile_definitions(HelloConsole PRIVATE win32)
endif()

