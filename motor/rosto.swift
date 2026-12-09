// super-carrossel · acha os rostos das imagens com o Vision do macOS (nada sai do computador).
// Uso: swift rosto.swift <img1> [img2 ...]
// Sai um JSON por linha: {"arq": "...", "w": 1080, "h": 1350, "rostos": [{"x","y","w","h","olhos_y"}]} (px, origem no canto de cima)
import Foundation
import Vision
import CoreImage

for caminho in CommandLine.arguments.dropFirst() {
  let url = URL(fileURLWithPath: caminho)
  guard let ci = CIImage(contentsOf: url) else { print("{\"arq\":\"\(caminho)\",\"erro\":\"não abriu\"}"); continue }
  let W = ci.extent.width, H = ci.extent.height
  let req = VNDetectFaceLandmarksRequest()
  let h = VNImageRequestHandler(ciImage: ci)
  try? h.perform([req])
  var rostos: [String] = []
  for f in req.results ?? [] {
    let b = f.boundingBox
    let x = b.minX * W, w = b.width * W, hh = b.height * H
    let y = (1 - b.maxY) * H
    var olhos = y + hh * 0.4
    if let l = f.landmarks?.leftEye, let r = f.landmarks?.rightEye {
      let pts = l.normalizedPoints + r.normalizedPoints
      let my = pts.map { Double($0.y) }.reduce(0, +) / Double(pts.count)
      olhos = (1 - (b.minY + CGFloat(my) * b.height)) * H
    }
    rostos.append(String(format: "{\"x\":%.0f,\"y\":%.0f,\"w\":%.0f,\"h\":%.0f,\"olhos_y\":%.0f}", x, y, w, hh, olhos))
  }
  let arq = caminho.replacingOccurrences(of: "\"", with: "\\\"")
  print("{\"arq\":\"\(arq)\",\"w\":\(Int(W)),\"h\":\(Int(H)),\"rostos\":[\(rostos.joined(separator: ","))]}")
}
