// 把文字轉成 SVG 外框（字級 100）。輸入：stdin 的 JSON ["字型|文字", ...]；輸出：{"字型|文字": {"d":…, "w":…}}
import CoreText
import Foundation
let keys = try! JSONSerialization.jsonObject(with: FileHandle.standardInput.readDataToEndOfFile()) as! [String]
func n(_ v: CGFloat) -> String { let r = (v * 10).rounded() / 10; return r == r.rounded() ? String(Int(r)) : String(format: "%.1f", Double(r)) }
var out: [String: Any] = [:]
for k in keys {
  let i = k.firstIndex(of: "|")!
  let font = CTFontCreateWithName(String(k[..<i]) as CFString, 100, nil)
  let s = NSAttributedString(string: String(k[k.index(after: i)...]), attributes: [NSAttributedString.Key(kCTFontAttributeName as String): font])
  let line = CTLineCreateWithAttributedString(s)
  var d = ""
  for run in CTLineGetGlyphRuns(line) as! [CTRun] {
    let f = (CTRunGetAttributes(run) as NSDictionary)[kCTFontAttributeName] as! CTFont
    let c = CTRunGetGlyphCount(run)
    var g = [CGGlyph](repeating: 0, count: c), p = [CGPoint](repeating: .zero, count: c)
    CTRunGetGlyphs(run, CFRange(), &g); CTRunGetPositions(run, CFRange(), &p)
    for j in 0..<c {
      var t = CGAffineTransform(a: 1, b: 0, c: 0, d: -1, tx: p[j].x, ty: -p[j].y)
      guard let path = CTFontCreatePathForGlyph(f, g[j], &t) else { continue }
      path.applyWithBlock { e in
        let q = e.pointee.points
        switch e.pointee.type {
        case .moveToPoint: d += "M\(n(q[0].x)) \(n(q[0].y))"
        case .addLineToPoint: d += "L\(n(q[0].x)) \(n(q[0].y))"
        case .addQuadCurveToPoint: d += "Q\(n(q[0].x)) \(n(q[0].y)) \(n(q[1].x)) \(n(q[1].y))"
        case .addCurveToPoint: d += "C\(n(q[0].x)) \(n(q[0].y)) \(n(q[1].x)) \(n(q[1].y)) \(n(q[2].x)) \(n(q[2].y))"
        case .closeSubpath: d += "Z"
        @unknown default: break
        }
      }
    }
  }
  out[k] = ["d": d, "w": Double(CTLineGetTypographicBounds(line, nil, nil, nil))]
}
FileHandle.standardOutput.write(try! JSONSerialization.data(withJSONObject: out, options: [.sortedKeys]))
