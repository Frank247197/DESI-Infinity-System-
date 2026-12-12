package com.atlas.ai.ui.tools

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Calculate
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

data class FormulaItem(val id: String, val name: String, val domain: String, val vars: List<String>)

@Composable
fun AtlasFormulaCalculator() {
    var searchText by remember { mutableStateOf("") }
    var selectedFormula by remember { mutableStateOf<FormulaItem?>(null) }
    var inputValues by remember { mutableStateOf<Map<String, String>>(emptyMap()) }
    var resultText by remember { mutableStateOf("") }

    // Mock Database of Formulas (In production, this comes from Python API)
    val formulaDatabase = listOf(
        FormulaItem("PHY_002", "Ohm's Law", "Physics", listOf("current_amps", "resistance_ohms")),
        FormulaItem("PHY_001", "Newton's Second Law", "Physics", listOf("mass_kg", "acceleration_m_s2")),
        FormulaItem("CHM_001", "Ideal Gas Law (Pressure)", "Chemistry", listOf("moles", "temperature_k", "volume_liters")),
        FormulaItem("MTH_001", "Area of Circle", "Math", listOf("radius"))
    )

    val filteredFormulas = formulaDatabase.filter { 
        it.name.contains(searchText, ignoreCase = true) || it.domain.contains(searchText, ignoreCase = true) 
    }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(Color(0xFF07111F))
            .padding(16.dp)
    ) {
        Text("ATLAS Formula Engine", color = Color(0xFFE5C477), fontSize = 24.sp, fontWeight = FontWeight.Bold)
        Text("Search 10,000+ Scientific Formulas", color = Color(0xFF9BAABD), fontSize = 12.sp)
        
        Spacer(modifier = Modifier.height(16.dp))

        // Search Bar
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .height(50.dp)
                .background(Color(0xFF192C3D), RoundedCornerShape(30.dp))
                .border(1.dp, Color(0xFF55DDF5), RoundedCornerShape(30.dp))
                .padding(horizontal = 16.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            Icon(Icons.Default.Search, contentDescription = "Search", tint = Color(0xFF55DDF5))
            Spacer(modifier = Modifier.width(8.dp))
            BasicTextField(
                value = searchText,
                onValueChange = { searchText = it },
                textStyle = androidx.compose.ui.text.TextStyle(color = Color.White),
                modifier = Modifier.weight(1f),
                decorationBox = { innerTextField ->
                    if (searchText.isEmpty()) Text("Search 'Ohms Law', 'Energy'...", color = Color.Gray)
                    innerTextField()
                }
            )
        }

        Spacer(modifier = Modifier.height(16.dp))

        if (selectedFormula == null) {
            // Show Search Results
            LazyColumn {
                items(filteredFormulas) { formula ->
                    Box(
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(vertical = 4.dp)
                            .background(Color(0xFF192C3D), RoundedCornerShape(12.dp))
                            .clickable { 
                                selectedFormula = formula 
                                inputValues = emptyMap()
                                resultText = ""
                            }
                            .padding(16.dp)
                    ) {
                        Column {
                            Text(formula.name, color = Color.White, fontWeight = FontWeight.Bold)
                            Text(formula.domain, color = Color(0xFF55DDF5), fontSize = 12.sp)
                        }
                    }
                }
            }
        } else {
            // Show Dynamic Input Form
            Column {
                Text(selectedFormula!!.name, color = Color(0xFFE5C477), fontSize = 20.sp, fontWeight = FontWeight.Bold)
                Spacer(modifier = Modifier.height(16.dp))
                
                selectedFormula!!.vars.forEach { variable ->
                    OutlinedTextField(
                        value = inputValues[variable] ?: "",
                        onValueChange = { newText ->
                            inputValues = inputValues + (variable to newText)
                        },
                        label = { Text(variable.replace("_", " ").uppercase()) },
                        keyboardOptions = androidx.compose.foundation.text.KeyboardOptions(keyboardType = KeyboardType.Number),
                        modifier = Modifier.fillMaxWidth().padding(vertical = 4.dp),
                        colors = OutlinedTextFieldDefaults.colors(
                            focusedBorderColor = Color(0xFF55DDF5),
                            focusedTextColor = Color.White,
                            unfocusedTextColor = Color.White
                        )
                    )
                }

                Spacer(modifier = Modifier.height(16.dp))

                Button(
                    onClick = {
                        // Here you would call the Python API via Retrofit
                        // For now, we simulate the result
                        resultText = "Calculating..."
                    },
                    modifier = Modifier.fillMaxWidth().height(50.dp),
                    colors = ButtonDefaults.buttonColors(containerColor = Color(0xFFE5C477)),
                    shape = RoundedCornerShape(12.dp)
                ) {
                    Icon(Icons.Default.Calculate, contentDescription = "Calc", tint = Color(0xFF07111F))
                    Spacer(modifier = Modifier.width(8.dp))
                    Text("Calculate Formula", color = Color(0xFF07111F), fontWeight = FontWeight.Bold)
                }

                Spacer(modifier = Modifier.height(16.dp))

                if (resultText.isNotEmpty()) {
                    Box(
                        modifier = Modifier
                            .fillMaxWidth()
                            .background(Color(0xFF263746), RoundedCornerShape(12.dp))
                            .padding(16.dp),
                        contentAlignment = Alignment.Center
                    ) {
                        Text(resultText, color = Color(0xFF55DDF5), fontSize = 24.sp, fontWeight = FontWeight.Bold)
                    }
                }

                TextButton(
                    onClick = { selectedFormula = null },
                    modifier = Modifier.align(Alignment.CenterHorizontally)
                ) {
                    Text("Back to Search", color = Color(0xFF9BAABD))
                }
            }
        }
    }
}
