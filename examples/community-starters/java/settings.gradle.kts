// Copyright 2026 OLO Labs; SPDX-License-Identifier: Apache-2.0
pluginManagement {
    plugins {
        val sdkVersion = providers.gradleProperty("toolgateSdkVersion").orNull
            ?: file("../../../VERSION").takeIf { it.isFile }?.readText()?.trim()
            ?: error("Set -PtoolgateSdkVersion to the installed SDK version")
        id("io.ololabs.toolgate.sdk") version sdkVersion
    }
    repositories {
        providers.gradleProperty("toolgateSdkRepo").orNull?.let { maven { url = uri(it) } }
        mavenLocal()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositories {
        providers.gradleProperty("toolgateSdkRepo").orNull?.let { maven { url = uri(it) } }
        mavenLocal()
        mavenCentral()
    }
}
rootProject.name = "community-java-line-count"
