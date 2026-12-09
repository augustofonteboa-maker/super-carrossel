// super-carrossel · raio-x de uma imagem com o Vision do macOS (nada sai do computador).
// Lê o texto (com a caixa de cada linha), os rostos (com a linha dos olhos) e onde o olhar cai primeiro (saliência).
// Uso: swift raio.swift <img1> [img2 ...]   (o raio_x.py compila uma vez com swiftc e guarda em ~/.cache)
// Sai um JSON por linha: {"arq","w","h","linhas":[{"t","c","x","y","w","h"}],"rostos":[{"x","y","w","h","olhos_y"}],"olhar":[{"x","y","w","h"}]}
// Coordenadas em px da imagem, origem no canto de cima à esquerda.
import Foundation
import Vision
import CoreImage

func esc(_ s: String) -> String {
  var o = ""
  for ch in s.unicodeScalars {
    switch ch {
    case "\"": o += "\\\""
    case "\\": o += "\\\\"
    case "\n", "\r", "\t": o += " "
    default:
      if ch.value < 0x20 { o += " " } else { o.unicodeScalars.append(ch) }
    }
  }
  return o
}

func caixa(_ b: CGRect, _ W: CGFloat, _ H: CGFloat) -> String {
  return String(format: "\"x\":%.0f,\"y\":%.0f,\"w\":%.0f,\"h\":%.0f", b.minX * W, (1 - b.maxY) * H, b.width * W, b.height * H)
}

for caminho in CommandLine.arguments.dropFirst() {
  let url = URL(fileURLWithPath: caminho)
  guard let ci = CIImage(contentsOf: url) else { print("{\"arq\":\"\(esc(caminho))\",\"erro\":\"não abriu\"}"); continue }
  let W = ci.extent.width, H = ci.extent.height
  let txt = VNRecognizeTextRequest()
  txt.recognitionLevel = .accurate
  txt.recognitionLanguages = ["pt-BR", "en-US", "es-ES"]
  txt.usesLanguageCorrection = true
  let ros = VNDetectFaceLandmarksRequest()
  let olh = VNGenerateAttentionBasedSaliencyImageRequest()
  let h = VNImageRequestHandler(ciImage: ci)
  try? h.perform([txt, ros, olh])

  var linhas: [String] = []
  for o in txt.results ?? [] {
    guard let c = o.topCandidates(1).first else { continue }
    linhas.append("{\"t\":\"\(esc(c.string))\",\"c\":\(String(format: "%.2f", c.confidence)),\(caixa(o.boundingBox, W, H))}")
  }
  var rostos: [String] = []
  for f in ros.results ?? [] {
    let b = f.boundingBox
    var olhos = (1 - b.maxY) * H + b.height * H * 0.4
    if let l = f.landmarks?.leftEye, let r = f.landmarks?.rightEye {
      let pts = l.normalizedPoints + r.normalizedPoints
      let my = pts.map { Double($0.y) }.reduce(0, +) / Double(pts.count)
      olhos = (1 - (b.minY + CGFloat(my) * b.height)) * H
    }
    rostos.append("{\(caixa(b, W, H)),\"olhos_y\":\(String(format: "%.0f", olhos))}")
  }
  var olhar: [String] = []
  if let s = olh.results?.first as? VNSaliencyImageObservation {
    for o in s.salientObjects ?? [] { olhar.append("{\(caixa(o.boundingBox, W, H))}") }
  }
  print("{\"arq\":\"\(esc(caminho))\",\"w\":\(Int(W)),\"h\":\(Int(H)),\"linhas\":[\(linhas.joined(separator: ","))],\"rostos\":[\(rostos.joined(separator: ","))],\"olhar\":[\(olhar.joined(separator: ","))]}")
}
