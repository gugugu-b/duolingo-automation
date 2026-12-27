import Foundation
import AppKit
import Vision
let path = CommandLine.arguments[1]
let img = NSImage(contentsOfFile: path)!
var r = NSRect(origin: .zero, size: img.size)
let cg = img.cgImage(forProposedRect: &r, context: nil, hints: nil)!
let W = CGFloat(cg.width), H = CGFloat(cg.height)
let req = VNRecognizeTextRequest { req, err in
  for o in (req.results as? [VNRecognizedTextObservation] ?? []) {
    if let c = o.topCandidates(1).first {
      let b = o.boundingBox
      let x = Int(b.origin.x * W), y = Int((1 - b.origin.y - b.height) * H)
      let w = Int(b.width * W), h = Int(b.height * H)
      print("\(c.string)\t[\(x),\(y) \(w)x\(h)]")
    }
  }
}
req.recognitionLevel = .accurate
req.recognitionLanguages = ["zh-Hans", "en-US"]
try VNImageRequestHandler(cgImage: cg).perform([req])