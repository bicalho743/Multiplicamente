// Lê o texto de uma captura de tela (usado pelo teste de abertura). Uso: swift ler_tela.swift tela.png
// Modo rápido: o modo preciso falha no Mac virtual do Codemagic (sem Neural Engine).
import Vision
import Foundation

let pedido = VNRecognizeTextRequest()
pedido.recognitionLevel = .fast
do {
    try VNImageRequestHandler(url: URL(fileURLWithPath: CommandLine.arguments[1])).perform([pedido])
} catch {
    FileHandle.standardError.write("Leitura de texto indisponível: \(error)\n".data(using: .utf8)!)
    exit(1)
}
for linha in pedido.results ?? [] {
    if let texto = linha.topCandidates(1).first?.string { print(texto) }
}
