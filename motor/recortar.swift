// super-carrossel · recorta a pessoa (ou o objeto principal) da foto com o Vision do próprio macOS.
// Uso: swift recortar.swift <foto> <saida.png>
// Sai um PNG do mesmo tamanho da foto, fundo transparente. Nada é baixado, nada sai do computador.
import Foundation
import Vision
import CoreImage
import AppKit

let args = CommandLine.arguments
guard args.count == 3 else { fputs("uso: recortar.swift <foto> <saida.png>\n", stderr); exit(2) }
let entrada = URL(fileURLWithPath: args[1]), saida = URL(fileURLWithPath: args[2])
guard let ci = CIImage(contentsOf: entrada, options: [.applyOrientationProperty: true]) else {
  fputs("✗ não consegui abrir a foto \(args[1])\n", stderr); exit(1)
}
let req = VNGenerateForegroundInstanceMaskRequest()
let h = VNImageRequestHandler(ciImage: ci)
do { try h.perform([req]) } catch { fputs("✗ o Vision falhou: \(error)\n", stderr); exit(1) }
guard let r = req.results?.first, !r.allInstances.isEmpty else {
  fputs("✗ não achei pessoa nem objeto em destaque nessa foto\n", stderr); exit(1)
}
let buf = try r.generateMaskedImage(ofInstances: r.allInstances, from: h, croppedToInstancesExtent: false)
let out = CIImage(cvPixelBuffer: buf)
let ctx = CIContext()
guard let cs = CGColorSpace(name: CGColorSpace.sRGB) else { exit(1) }
try ctx.writePNGRepresentation(of: out, to: saida, format: .RGBA8, colorSpace: cs)
print("✓ recorte: \(saida.path)")
