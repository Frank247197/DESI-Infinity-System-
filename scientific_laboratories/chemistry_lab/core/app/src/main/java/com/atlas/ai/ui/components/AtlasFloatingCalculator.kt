package com.atlas.ai.ui.components

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Calculate
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import com.atlas.ai.ui.tools.AtlasFormulaCalculator

@Composable
fun AtlasFloatingCalculator() {
    var isCalculatorOpen by remember { mutableStateOf(false) }

    // This Box wraps every Lab screen
    Box(modifier = Modifier.fillMaxSize()) {
        // YOUR LAB CONTENT GOES HERE
        // e.g., PhysicsLabScreen(), ChemistryLabScreen()

        // The Floating Button
        FloatingActionButton(
            onClick = { isCalculatorOpen = true },
            modifier = Modifier
                .align(Alignment.BottomEnd)
                .padding(16.dp),
            containerColor = Color(0xFFE5C477) // ATLAS Gold
        ) {
            Icon(Icons.Default.Calculate, contentDescription = "Calculator", tint = Color(0xFF07111F))
        }

        // The Pop-up Dialog
        if (isCalculatorOpen) {
            AlertDialog(
                onDismissRequest = { isCalculatorOpen = false },
                containerColor = Color(0xFF07111F),
                modifier = Modifier.fillMaxSize(0.95f),
                title = { Text("Universal Calculator", color = Color(0xFFE5C477)) },
                text = {
                    // Loads the Formula Calculator we built earlier
                    AtlasFormulaCalculator() 
                },
                confirmButton = {
                    TextButton(onClick = { isCalculatorOpen = false }) {
                        Text("Close", color = Color(0xFF55DDF5))
                    }
                }
            )
        }
    }
}
