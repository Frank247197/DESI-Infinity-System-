package com.atlas.ai

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.material3.Button
import androidx.compose.material3.Text
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.atlas.ai.ui.home.AtlasHomeScreen

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            // This state controls which screen is currently visible
            var currentScreen by remember { mutableStateOf("home") }

            when (currentScreen) {
                "home" -> {
                    AtlasHomeScreen(
                        userName = "Franklin Obunezi",
                        onFeatureClick = { featureTitle ->
                            // THIS IS THE COMBINATION: We take the visual click and route it to the backend logic
                            when (featureTitle) {
                                "Study AI" -> currentScreen = "study_ai"
                                "Medicine & Health" -> currentScreen = "medical"
                                "Security Center" -> currentScreen = "security"
                                "Business & Finance" -> currentScreen = "business"
                                "Knowledge Graph" -> currentScreen = "knowledge_graph"
                                else -> {
                                    // Fallback for features we haven't built screens for yet
                                    println("API ROUTE: Sending $featureTitle to ATLAS Universal Kernel")
                                }
                            }
                        },
                        onNavigationClick = { navItem ->
                            // Routes the bottom bar clicks (Home, Library, AI Agents, etc.)
                            println("NAVIGATION: Switching to $navItem")
                        }
                    )
                }
                
                // These are the placeholder screens for the backend features
                "study_ai" -> BackendPlaceholderScreen("Study AI (50 Professors)", "Connecting to atlas_universal_academic_engine.py...", onBack = { currentScreen = "home" })
                "medical" -> BackendPlaceholderScreen("Medicine & Health (RemoteCare)", "Connecting to atlas_medical_lab_simulator.py...", onBack = { currentScreen = "home" })
                "security" -> BackendPlaceholderScreen("Security Center", "Connecting to Aegis Security AI...", onBack = { currentScreen = "home" })
                "business" -> BackendPlaceholderScreen("Business & Finance", "Connecting to atlas_acsi_business_finance.py...", onBack = { currentScreen = "home" })
                "knowledge_graph" -> BackendPlaceholderScreen("Knowledge Graph", "Connecting to atlas_graph_rag_engine.py...", onBack = { currentScreen = "home" })
            }
        }
    }
}

// A temporary screen to prove that the navigation is working perfectly
@Composable
fun BackendPlaceholderScreen(title: String, backendAction: String, onBack: () -> Unit) {
    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(Color(0xFF07111F)),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center
    ) {
        Text(text = title, color = Color(0xFFE5C477), fontSize = 24.sp, fontWeight = FontWeight.Bold)
        Spacer(modifier = Modifier.height(16.dp))
        Text(text = backendAction, color = Color.LightGray, fontSize = 14.sp)
        Spacer(modifier = Modifier.height(32.dp))
        Button(onClick = onBack) {
            Text("Return to Command Center")
        }
    }
}
