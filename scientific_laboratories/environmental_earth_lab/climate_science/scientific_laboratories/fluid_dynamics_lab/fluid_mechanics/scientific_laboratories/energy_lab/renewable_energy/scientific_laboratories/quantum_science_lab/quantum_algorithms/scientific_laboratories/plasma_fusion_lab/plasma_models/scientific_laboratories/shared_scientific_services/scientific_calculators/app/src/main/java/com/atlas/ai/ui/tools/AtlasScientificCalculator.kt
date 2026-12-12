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
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlin.math.*

@Composable
fun AtlasScientificCalculator() {
    var display by remember { mutableStateOf("0") }
    var currentInput by remember { mutableStateOf("") }
    var currentOperation by remember { mutableStateOf<String?>(null) }
    var previousValue by remember { mutableStateOf<Double?>(null) }

    // The full layout of the calculator
    val buttons = listOf(
        "sin", "cos", "tan", "log", "ln",
        "√", "x²", "x^y", "π", "e",
        "7", "8", "9", "÷", "DEL",
        "4", "5", "6", "×", "AC",
        "1", "2", "3", "-", "Ans",
        "0", ".", "+/-", "+", "="
    )

    fun calculateResult() {
        val current = currentInput.toDoubleOrNull() ?: return
        val prev = previousValue ?: return
        
        val result = when (currentOperation) {
            "+" -> prev + current
            "-" -> prev - current
            "×" -> prev * current
            "÷" -> if (current != 0.0) prev / current else Double.NaN
            else -> current
        }
        
        display = if (result.isNaN()) "Error" else result.toString()
        currentInput = display
        previousValue = result
        currentOperation = null
    }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(Color(0xFF07111F)) // Deep space background
            .padding(16.dp)
    ) {
        Text(
            "ATLAS Scientific Calculator",
            color = Color(0xFFE5C477), // Gold
            fontSize = 24.sp,
            fontWeight = FontWeight.Bold
        )
        Text(
            "Universal Math & Physics Engine",
            color = Color(0xFF9BAABD),
            fontSize = 12.sp
        )
        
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
                val isNumber = button.toDoubleOrNull() != null || button == "."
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
                                "AC" -> {
                                    display = "0"; currentInput = ""; previousValue = null; currentOperation = null
                                }
                                "DEL" -> {
                                    if (currentInput.length > 1) currentInput = currentInput.dropLast(1) else currentInput = ""
                                    display = if (currentInput.isEmpty()) "0" else currentInput
                                }
                                "=" -> calculateResult()
                                "+", "-", "×", "÷" -> {
                                    previousValue = currentInput.toDoubleOrNull()
                                    currentOperation = button
                                    currentInput = ""
                                }
                                "π" -> {
                                    currentInput = PI.toString(); display = currentInput
                                }
                                "e" -> {
                                    currentInput = E.toString(); display = currentInput
                                }
                                "√" -> {
                                    val valToRoot = currentInput.toDoubleOrNull()
                                    if (valToRoot != null && valToRoot >= 0) {
                                        val root = sqrt(valToRoot)
                                        display = root.toString(); currentInput = display
                                    } else {
                                        display = "Error"
                                    }
                                }
                                "x²" -> {
                                    val valToSquare = currentInput.toDoubleOrNull()
                                    if (valToSquare != null) {
                                        val sq = valToSquare.pow(2)
                                        display = sq.toString(); currentInput = display
                                    }
                                }
                                "sin", "cos", "tan", "log", "ln" -> {
                                    val valToTrig = currentInput.toDoubleOrNull()
                                    if (valToTrig != null) {
                                        val res = when(button) {
                                            "sin" -> sin(Math.toRadians(valToTrig))
                                            "cos" -> cos(Math.toRadians(valToTrig))
                                            "tan" -> tan(Math.toRadians(valToTrig))
                                            "log" -> log10(valToTrig)
                                            "ln" -> ln(valToTrig)
                                            else -> 0.0
                                        }
                                        display = res.toString(); currentInput = display
                                    }
                                }
                                else -> {
                                    if (display == "0" || display == "Error") {
                                        currentInput = button
                                    } else {
                                        currentInput += button
                                    }
                                    display = currentInput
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
