package com.atlas.ai.ui.tools

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Text
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

@Composable
fun AtlasScientificCalculator() {
    var display by remember { mutableStateOf("0") }
    
    // Math, Physics, and Chemistry constants/functions
    val buttons = listOf(
        "sin", "cos", "tan", "log", "ln",
        "√", "x²", "x^y", "π", "e",
        "7", "8", "9", "÷", "DEL",
        "4", "5", "6", "×", "AC",
        "1", "2", "3", "-", "Ans",
        "0", ".", "+/-", "+", "="
    )

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(Color(0xFF07111F))
            .padding(16.dp)
    ) {
        Text("ATLAS Science Calculator", color = Color(0xFFE5C477), fontSize = 24.sp, fontWeight = FontWeight.Bold)
        Spacer(modifier = Modifier.height(8.dp))
        Text("Mass, Physics, Chemistry & Math", color = Color.LightGray, fontSize = 12.sp)
        
        Spacer(modifier = Modifier.height(24.dp))
        
        // Display Screen
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .height(120.dp)
                .background(Color(0xFF192C3D), RoundedCornerShape(16.dp))
                .padding(16.dp),
            contentAlignment = Alignment.BottomEnd
        ) {
            Text(
                text = display,
                color = Color.White,
                fontSize = 40.sp,
                fontWeight = FontWeight.Light
            )
        }

        Spacer(modifier = Modifier.height(24.dp))

        // Calculator Grid
        LazyVerticalGrid(
            columns = GridCells.Fixed(5),
            modifier = Modifier.weight(1f),
            horizontalArrangement = Arrangement.spacedBy(8.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            items(buttons) { button ->
                val isNumber = button.toIntOrNull() != null || button == "."
                val isAction = button in listOf("=", "AC", "DEL")
                
                Box(
                    modifier = Modifier
                        .aspectRatio(1f)
                        .clip(RoundedCornerShape(12.dp))
                        .background(
                            when {
                                isAction -> Color(0xFFE5C477) // Gold for action
                                isNumber -> Color(0xFF263746)  // Dark for numbers
                                else -> Color(0xFF192C3D)      // Muted for math functions
                            }
                        )
                        .clickable {
                            when (button) {
                                "AC" -> display = "0"
                                "DEL" -> if (display.length > 1) display = display.dropLast(1) else display = "0"
                                "=" -> {
                                    // Here is where you will eventually call the Python backend
                                    // to calculate complex formulas using atlas_acsi_math_physics.py
                                    display = "Calculating..."
                                }
                                else -> {
                                    if (display == "0" || display == "Calculating...") display = button else display += button
                                }
                            }
                        },
                    contentAlignment = Alignment.Center
                ) {
                    Text(
                        text = button,
                        color = if (isAction) Color(0xFF07111F) else Color.White,
                        fontSize = 18.sp,
                        fontWeight = FontWeight.Bold
                    )
                }
            }
        }
    }
}
