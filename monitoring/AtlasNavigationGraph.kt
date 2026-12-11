package com.atlas.ai

import androidx.compose.runtime.Composable
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import com.atlas.ai.ui.chat.AtlasChatScreen
import com.atlas.ai.ui.home.AtlasHomeScreen
import com.atlas.ai.ui.onboarding.AtlasLanguageSelectionScreen
import com.atlas.ai.ui.profile.AtlasProfileSetupScreen

@Composable
fun AtlasNavigationGraph() {
    val navController = rememberNavController()

    NavHost(navController = navController, startDestination = "language_setup") {
        
        // 1. Language Selection (First time opening)
        composable("language_setup") {
            AtlasLanguageSelectionScreen(onLanguageSelected = { language ->
                // Save language to local storage here, then go to profile
                navController.navigate("profile_setup")
            })
        }

        // 2. Profile Setup
        composable("profile_setup") {
            AtlasProfileSetupScreen(onProfileSaved = {
                navController.navigate("home") {
                    popUpTo("language_setup") { inclusive = true } // Prevent going back to setup
                }
            })
        }

        // 3. Home Screen
        composable("home") {
            AtlasHomeScreen(
                onFeatureClick = { feature ->
                    if (feature == "Study AI" || feature == "Research & Science") {
                        navController.navigate("chat")
                    }
                },
                onNavigationClick = { nav ->
                    if (nav == "AI Agents") navController.navigate("chat")
                }
            )
        }

        // 4. The Chat Interface
        composable("chat") {
            AtlasChatScreen()
        }
    }
}
