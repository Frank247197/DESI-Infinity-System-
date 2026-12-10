package com.atlas.ai.security

import androidx.biometric.BiometricManager
import androidx.biometric.BiometricPrompt
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.core.content.ContextCompat
import androidx.fragment.app.FragmentActivity
import androidx.compose.ui.unit.sp

@Composable
fun AtlasBiometricAuth(
    onAuthSuccess: () -> Unit,
    onAuthFailed: () -> Unit
) {
    val context = LocalContext.current
    val activity = context as FragmentActivity

    // Check if device supports Face or Fingerprint
    val biometricManager = BiometricManager.from(context)
    when (biometricManager.canAuthenticate(BiometricManager.Authenticators.BIOMETRIC_STRONG)) {
        BiometricManager.BIOMETRIC_SUCCESS -> {
            // Device supports Biometrics, show prompt
            val executor = ContextCompat.getMainExecutor(context)
            val biometricPrompt = BiometricPrompt(activity, executor,
                object : BiometricPrompt.AuthenticationCallback() {
                    override fun onAuthenticationSucceeded(result: BiometricPrompt.AuthenticationResult) {
                        super.onAuthenticationSucceeded(result)
                        onAuthSuccess()
                    }

                    override fun onAuthenticationError(errorCode: Int, errString: CharSequence) {
                        super.onAuthenticationError(errorCode, errString)
                        onAuthFailed()
                    }

                    override fun onAuthenticationFailed() {
                        super.onAuthenticationFailed()
                        onAuthFailed()
                    }
                })

            val promptInfo = BiometricPrompt.PromptInfo.Builder()
                .setTitle("ATLAS Security")
                .setSubtitle("Scan your face or fingerprint to enter the ecosystem")
                .setNegativeButtonText("Cancel")
                .build()

            // Automatically trigger the Face ID prompt
            biometricPrompt.authenticate(promptInfo)
        }
        else -> {
            // Device doesn't support biometrics
            Text("Biometric authentication not available on this device.", color = Color.Red, fontSize = 12.sp)
            onAuthSuccess() // Fallback to normal login for testing
        }
    }
}
