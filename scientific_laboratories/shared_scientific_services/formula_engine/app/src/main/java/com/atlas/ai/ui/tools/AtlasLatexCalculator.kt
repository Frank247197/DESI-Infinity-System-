package com.atlas.ai.ui.tools

import android.webkit.WebView
import android.webkit.WebViewClient
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.viewinterop.AndroidView

@Composable
fun AtlasLatexCalculator() {
    var formulaLatex by remember { mutableStateOf("E = mc^2") }
    var formulaName by remember { mutableStateOf("Mass-Energy Equivalence") }
    var resultText by remember { mutableStateOf("Awaiting Input...") }
    var var1 by remember { mutableStateOf("") }
    var var2 by remember { mutableStateOf("") }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(Color(0xFF07111F))
            .padding(16.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text("ATLAS Visual Calculator", color = Color(0xFFE5C477), fontSize = 24.sp, fontWeight = FontWeight.Bold)
        Spacer(modifier = Modifier.height(20.dp))

        // THE VISUAL DISPLAY (KaTeX WebView)
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .height(150.dp)
                .background(Color(0xFF192C3D), RoundedCornerShape(16.dp))
                .padding(16.dp),
            contentAlignment = Alignment.Center
        ) {
            AndroidView(
                factory = { context ->
                    WebView(context).apply {
                        webViewClient = WebViewClient()
                        settings.javaScriptEnabled = true
                        settings.loadWithOverviewMode = true
                        settings.useWideViewPort = true
                        setBackgroundColor(android.graphics.Color.TRANSPARENT)
                        
                        // HTML template with KaTeX for rendering math formulas
                        val html = """
                            <html>
                            <head>
                            <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.css">
                            <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.js"></script>
                            <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/contrib/auto-render.min.js"
                                onload="renderMathInElement(document.body);"></script>
                            <style>
                                body { display: flex; justify-content: center; align-items: center; height: 100%; margin: 0; color: white; font-size: 32px; }
                            </style>
                            </head>
                            <body>
                                $$ $formulaLatex $$
                            </body>
                            </html>
                        """.trimIndent()
                        loadDataWithBaseURL(null, html, "text/html", "utf-8", null)
                    }
                },
                modifier = Modifier.fillMaxSize(),
                update = { webView ->
                    // Update formula dynamically
                    webView.loadUrl("javascript:document.body.innerHTML = '$$ $formulaLatex $$';renderMathInElement(document.body);")
                }
            )
        }

        Spacer(modifier = Modifier.height(24.dp))
        Text(formulaName, color = Color.White, fontSize = 18.sp)

        Spacer(modifier = Modifier.height(24.dp))

        // Dynamic Inputs (Simplified for example)
        if (formulaName == "Mass-Energy Equivalence") {
            OutlinedTextField(
                value = var1,
                onValueChange = { var1 = it },
                label = { Text("Mass (kg)") },
                keyboardOptions = androidx.compose.foundation.text.KeyboardOptions(keyboardType = KeyboardType.Number),
                modifier = Modifier.fillMaxWidth(),
                colors = OutlinedTextFieldDefaults.colors(focusedTextColor = Color.White)
            )
        } else if (formulaName == "Ohm's Law") {
            OutlinedTextField(
                value = var1,
                onValueChange = { var1 = it },
                label = { Text("Current (Amps)") },
                keyboardOptions = androidx.compose.foundation.text.KeyboardOptions(keyboardType = KeyboardType.Number),
                modifier = Modifier.fillMaxWidth(),
                colors = OutlinedTextFieldDefaults.colors(focusedTextColor = Color.White)
            )
            Spacer(modifier = Modifier.height(8.dp))
            OutlinedTextField(
                value = var2,
                onValueChange = { var2 = it },
                label = { Text("Resistance (Ohms)") },
                keyboardOptions = androidx.compose.foundation.text.KeyboardOptions(keyboardType = KeyboardType.Number),
                modifier = Modifier.fillMaxWidth(),
                colors = OutlinedTextFieldDefaults.colors(focusedTextColor = Color.White)
            )
        }

        Spacer(modifier = Modifier.height(16.dp))

        Button(
            onClick = {
                // Simulate Backend Calculation
                if (formulaName == "Mass-Energy Equivalence") {
                    val m = var1.toDoubleOrNull() ?: 0.0
                    resultText = "${m * (299792458.0 * 299792458.0)} Joules"
                } else if (formulaName == "Ohm's Law") {
                    val i = var1.toDoubleOrNull() ?: 0.0
                    val r = var2.toDoubleOrNull() ?: 0.0
                    resultText = "${i * r} Volts"
                }
            },
            modifier = Modifier.fillMaxWidth().height(50.dp),
            colors = ButtonDefaults.buttonColors(containerColor = Color(0xFFE5C477)),
            shape = RoundedCornerShape(12.dp)
        ) {
            Text("Solve Equation", color = Color(0xFF07111F), fontWeight = FontWeight.Bold)
        }

        Spacer(modifier = Modifier.height(24.dp))

        Text(resultText, color = Color(0xFF55DDF5), fontSize = 24.sp, fontWeight = FontWeight.Bold)
    }
}
