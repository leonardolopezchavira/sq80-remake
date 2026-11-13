#include "HdKeyboard.h"

#include <cmath>

#include "EditorView.h"
#include "HdDraw.h"

namespace sq8l::gui {

namespace {

using namespace hd;

// Form pixels, in the strip.
constexpr float kX = 14, kY = 10, kW = EditorView::kWidth - 2 * kX, kKeyH = HdKeyboard::kHeight - kY - 12;
constexpr int kWhites = 36;
constexpr float kWW = kW / kWhites;               // a white key's pitch
constexpr float kBW = kWW * 0.62f, kBH = kKeyH * 0.62f;  // black keys

bool isBlack(int n) {
    const int k = n % 12;
    return k == 1 || k == 3 || k == 6 || k == 8 || k == 10;
}

int whitesBefore(int n) {
    int w = 0;
    for (int m = HdKeyboard::kFirstNote; m < n; m++)
        if (!isBlack(m)) w++;
    return w;
}

float blackX(int n) { return kX + whitesBefore(n) * kWW - kWW * 0.31f; }

}  // namespace

int HdKeyboard::noteAt(float x, float y) {
    if (x < kX || x >= kX + kW || y < kY || y >= kY + kKeyH) return -1;
    if (y < kY + kBH)
        for (int n = kFirstNote; n < kFirstNote + kNumKeys; n++)
            if (isBlack(n) && x >= blackX(n) && x < blackX(n) + kBW) return n;
    const int wi = int((x - kX) / kWW);
    for (int n = kFirstNote, w = 0; n < kFirstNote + kNumKeys; n++)
        if (!isBlack(n) && w++ == wi) return n;
    return -1;
}

void HdKeyboard::render(double scale, Bitmap& out, int pressed) {
    const float S = float(scale);
    const int W = int(std::lround(EditorView::kWidth * scale)), H = int(std::lround(kHeight * scale));
    if (out.width() != W || out.height() != H) out.resize(W, H, 0);
    Hd hd{out, Rect{0, 0, W, H}};
    hd.fill(hd.clip, rgb(20, 21, 24));
    hd.rect(0, 0, float(W), 2 * S, rgb(12, 13, 15));  // the editor's lower edge
    hd.rect((kX - 4) * S, (kY - 4) * S, (kX + kW + 4) * S, (kY + kKeyH + 4) * S, rgb(8, 8, 9));
    auto vertical = [](Color top, Color bottom) { return [=](float, float fy) { return mix(top, bottom, fy); }; };
    for (int n = kFirstNote, w = 0; n < kFirstNote + kNumKeys; n++) {
        if (isBlack(n)) continue;
        const float x = kX + w++ * kWW;
        const bool down = n == pressed;
        hd.roundRect((x + 0.3f) * S, kY * S, (x + kWW - 0.3f) * S, (kY + kKeyH) * S, 1.2f * S,
                     down ? vertical(rgb(196, 200, 210), rgb(170, 176, 188))
                          : vertical(rgb(244, 242, 236), rgb(222, 220, 212)));
    }
    for (int n = kFirstNote; n < kFirstNote + kNumKeys; n++) {
        if (!isBlack(n)) continue;
        const float x = blackX(n);
        const bool down = n == pressed;
        hd.roundRect(x * S, (kY - 0.5f) * S, (x + kBW) * S, (kY + kBH) * S, 1.2f * S,
                     down ? vertical(rgb(90, 96, 110), rgb(70, 76, 90)) : vertical(rgb(40, 40, 44), rgb(10, 10, 12)));
    }
}

}  // namespace sq8l::gui
