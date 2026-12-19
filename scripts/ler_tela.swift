// Lê o texto de uma captura de tela (usado pelo teste de abertura). Uso: swift ler_tela.swift tela.png
import Vision
import Foundation

let pedido = VNRecognizeTextRequest()
pedido.recognitionLanguages = ["pt-BR"]
try VNImageRequestHandler(url: URL(fileURLWithPath: CommandLine.arguments[1])).perform([pedido])
for linha in pedido.results ?? [] {
    if let texto = linha.topCandidates(1).first?.string { print(texto) }
}
