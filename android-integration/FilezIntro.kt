package com.example.filez.intro

import com.example.filez.R // Replace with the R class from your app's namespace.
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.snapshotFlow
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import com.airbnb.lottie.compose.LottieAnimation
import com.airbnb.lottie.compose.LottieCompositionSpec
import com.airbnb.lottie.compose.animateLottieCompositionAsState
import com.airbnb.lottie.compose.rememberLottieComposition
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.withTimeoutOrNull

private val FilezBackground = Color(0xFF080B11)

/** Full-window, responsive Lottie intro. Call onFinished to navigate to the app's first screen. */
@Composable
fun FilezIntro(onFinished: () -> Unit) {
    val compositionResult = rememberLottieComposition(
        LottieCompositionSpec.RawRes(R.raw.filez_logo_intro)
    )
    val composition by compositionResult
    val progress by animateLottieCompositionAsState(
        composition = composition,
        iterations = 1
    )

    LaunchedEffect(compositionResult.isComplete, composition) {
        when {
            composition != null -> {
                withTimeoutOrNull(8_000) {
                    snapshotFlow { progress }.first { it >= 1f }
                }
                onFinished()
            }
            compositionResult.isFailure -> onFinished()
        }
    }

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(FilezBackground)
            .semantics { contentDescription = "Filez wird gestartet" }
    ) {
        if (composition != null) {
            LottieAnimation(
                composition = composition,
                progress = { progress },
                modifier = Modifier.fillMaxSize(),
                contentScale = ContentScale.Fit
            )
        }
    }
}
