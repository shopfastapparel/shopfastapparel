import { useRef, useState } from "react";
import { createFileRoute } from "@tanstack/react-router";
import { SiteLayout } from "@/components/SiteLayout";
import { Button } from "@/components/ui/button";
import { buildSelfHostedSignatureHtml } from "@/lib/email-constants";
import { Check, Copy, Code2, Sun, Moon, Sparkles, Mail, ShieldCheck } from "lucide-react";
import { toast } from "sonner";

export const Route = createFileRoute("/signature")({
  head: () => ({
    meta: [
      { title: "Self-Hosted Animated Email Signature | Fast Custom Apparel" },
      { name: "robots", content: "noindex, nofollow" },
    ],
  }),
  component: SignaturePage,
});

function SignaturePage() {
  const [badge, setBadge] = useState<"johnson" | "dash">("johnson");
  const [email, setEmail] = useState<string>("info@shopfastapparel.com");
  const [includeExtraSocials, setIncludeExtraSocials] = useState<boolean>(false);
  const [previewTheme, setPreviewTheme] = useState<"light" | "dark">("light");
  const [copiedRich, setCopiedRich] = useState(false);
  const [copiedHtml, setCopiedHtml] = useState(false);

  const previewRef = useRef<HTMLDivElement>(null);

  const signatureHtml = buildSelfHostedSignatureHtml({
    badge,
    email,
    includeFacebookAndEtsy: includeExtraSocials,
  });

  // For local preview before/after deploy, render relative `/images/signature/...` visually while copying absolute `https://www.shopfastapparel.com/images/signature/...`!
  const localPreviewHtml = signatureHtml.replaceAll(
    "https://www.shopfastapparel.com/images/signature",
    "/images/signature"
  );

  const handleCopyRendered = async () => {
    try {
      if (typeof ClipboardItem !== "undefined" && navigator.clipboard?.write) {
        const htmlBlob = new Blob([signatureHtml], { type: "text/html" });
        const textBlob = new Blob(
          [
            `Tavarus Johnson\nFounder + Lead Designer | Fast Custom Apparel of GA\nSubsidiary of Johnson Apparel Enterprises of GA\n9AM - 8PM EST | (678) 491-2655 | ${email}\nhttps://www.shopfastapparel.com`,
          ],
          { type: "text/plain" }
        );
        await navigator.clipboard.write([
          new ClipboardItem({
            "text/html": htmlBlob,
            "text/plain": textBlob,
          }),
        ]);
      } else if (previewRef.current) {
        const range = document.createRange();
        range.selectNodeContents(previewRef.current);
        const sel = window.getSelection();
        sel?.removeAllRanges();
        sel?.addRange(range);
        document.execCommand("copy");
        sel?.removeAllRanges();
      }
      setCopiedRich(true);
      toast.success("Signature copied! Paste directly into Gmail, Apple Mail, or Outlook settings.");
      setTimeout(() => setCopiedRich(false), 3000);
    } catch {
      toast.error("Could not auto-copy — highlight the signature preview box and press Cmd+C.");
    }
  };

  const handleCopyRawHtml = async () => {
    try {
      await navigator.clipboard.writeText(signatureHtml);
      setCopiedHtml(true);
      toast.success("Raw HTML copied to clipboard!");
      setTimeout(() => setCopiedHtml(false), 3000);
    } catch {
      toast.error("Could not copy raw HTML.");
    }
  };

  return (
    <SiteLayout>
      <section className="mx-auto max-w-5xl px-4 py-12">
        <div className="mb-8">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-cyan-brand/15 text-cyan-700 text-xs font-extrabold uppercase tracking-wider mb-3 border border-cyan-brand/30">
            <ShieldCheck className="w-3.5 h-3.5" /> 100% Self-Hosted • $0/Month Forever
          </div>
          <h1 className="font-display text-3xl sm:text-4xl text-ink">
            Fast Apparel Animated Email Signature
          </h1>
          <p className="mt-2 text-muted-foreground max-w-2xl">
            Every animated GIF and button is now hosted permanently on{" "}
            <code className="text-xs bg-muted px-1.5 py-0.5 rounded font-semibold">
              shopfastapparel.com/images/signature/
            </code>{" "}
            with zero third-party subscriptions, zero tracking pixels, and built-in Dark Mode protection.
          </p>
        </div>

        {/* CONTROLS */}
        <div className="bg-card border-2 border-ink rounded-2xl p-5 mb-6 shadow-pop">
          <div className="grid sm:grid-cols-3 gap-5">
            <div>
              <p className="text-xs font-extrabold uppercase tracking-wider text-muted-foreground mb-2">
                Profile Badge Style
              </p>
              <div className="flex gap-2">
                <button
                  type="button"
                  onClick={() => setBadge("johnson")}
                  className={`flex-1 px-3 py-2 rounded-lg text-xs font-bold border-2 transition-all ${
                    badge === "johnson"
                      ? "bg-ink text-white border-ink"
                      : "bg-background text-ink border-ink/20 hover:border-ink"
                  }`}
                >
                  Johnson Enterprises
                </button>
                <button
                  type="button"
                  onClick={() => setBadge("dash")}
                  className={`flex-1 px-3 py-2 rounded-lg text-xs font-bold border-2 transition-all ${
                    badge === "dash"
                      ? "bg-magenta-brand text-white border-ink"
                      : "bg-background text-ink border-ink/20 hover:border-ink"
                  }`}
                >
                  Dash Cheetah
                </button>
              </div>
            </div>

            <div>
              <p className="text-xs font-extrabold uppercase tracking-wider text-muted-foreground mb-2">
                Email Address Shown
              </p>
              <div className="flex gap-2">
                <button
                  type="button"
                  onClick={() => setEmail("info@shopfastapparel.com")}
                  className={`flex-1 px-2.5 py-2 rounded-lg text-xs font-bold border-2 transition-all truncate ${
                    email === "info@shopfastapparel.com"
                      ? "bg-ink text-white border-ink"
                      : "bg-background text-ink border-ink/20 hover:border-ink"
                  }`}
                >
                  info@shopfast...
                </button>
                <button
                  type="button"
                  onClick={() => setEmail("Shopfastapparel@gmail.com")}
                  className={`flex-1 px-2.5 py-2 rounded-lg text-xs font-bold border-2 transition-all truncate ${
                    email === "Shopfastapparel@gmail.com"
                      ? "bg-ink text-white border-ink"
                      : "bg-background text-ink border-ink/20 hover:border-ink"
                  }`}
                >
                  ...gmail.com
                </button>
              </div>
            </div>

            <div>
              <p className="text-xs font-extrabold uppercase tracking-wider text-muted-foreground mb-2">
                Social Icons &amp; Inbox Theme
              </p>
              <div className="flex gap-2">
                <button
                  type="button"
                  onClick={() => setIncludeExtraSocials((v) => !v)}
                  className={`flex-1 px-2.5 py-2 rounded-lg text-xs font-bold border-2 transition-all ${
                    includeExtraSocials
                      ? "bg-yellow-brand text-ink border-ink"
                      : "bg-background text-ink border-ink/20 hover:border-ink"
                  }`}
                >
                  {includeExtraSocials ? "FB + Etsy: ON" : "FB + Etsy: OFF"}
                </button>
                <button
                  type="button"
                  onClick={() => setPreviewTheme((t) => (t === "light" ? "dark" : "light"))}
                  className="px-3 py-2 rounded-lg text-xs font-bold border-2 border-ink/20 hover:border-ink bg-background text-ink inline-flex items-center gap-1.5"
                >
                  {previewTheme === "light" ? (
                    <>
                      <Moon className="w-3.5 h-3.5" /> Dark
                    </>
                  ) : (
                    <>
                      <Sun className="w-3.5 h-3.5" /> Light
                    </>
                  )}
                </button>
              </div>
            </div>
          </div>
        </div>

        {/* LIVE PREVIEW */}
        <div
          className={`rounded-2xl border-2 border-ink p-6 sm:p-10 transition-colors overflow-x-auto ${
            previewTheme === "dark" ? "bg-[#121212]" : "bg-[#F8FAFC]"
          }`}
        >
          <div className="flex items-center justify-between mb-4">
            <span
              className={`text-xs font-bold uppercase tracking-wider ${
                previewTheme === "dark" ? "text-slate-400" : "text-slate-500"
              }`}
            >
              Live {previewTheme === "dark" ? "Dark Mode" : "Light Mode"} Inbox Preview
            </span>
            <span
              className={`text-xs ${
                previewTheme === "dark" ? "text-slate-400" : "text-slate-500"
              }`}
            >
              Click any button to verify links
            </span>
          </div>

          <div
            ref={previewRef}
            className="inline-block"
            dangerouslySetInnerHTML={{ __html: localPreviewHtml }}
          />
        </div>

        {/* COPY ACTIONS */}
        <div className="mt-6 flex flex-wrap gap-3">
          <Button
            size="lg"
            onClick={handleCopyRendered}
            className="bg-magenta-brand hover:bg-magenta-brand/90 text-white font-bold border-2 border-ink shadow-pop h-13 px-6"
          >
            {copiedRich ? (
              <>
                <Check className="w-4 h-4 mr-2" /> Copied! Paste Into Gmail / Mail
              </>
            ) : (
              <>
                <Copy className="w-4 h-4 mr-2" /> Copy Animated Signature (1-Click)
              </>
            )}
          </Button>

          <Button
            size="lg"
            variant="outline"
            onClick={handleCopyRawHtml}
            className="border-2 border-ink text-ink font-bold hover:bg-ink hover:text-white h-13 px-6"
          >
            {copiedHtml ? (
              <>
                <Check className="w-4 h-4 mr-2" /> Raw HTML Copied
              </>
            ) : (
              <>
                <Code2 className="w-4 h-4 mr-2" /> Copy Raw HTML Code
              </>
            )}
          </Button>
        </div>

        {/* 30-SECOND INSTALL GUIDE */}
        <div className="mt-10 grid md:grid-cols-3 gap-5">
          <div className="bg-card border-2 border-ink rounded-xl p-5">
            <div className="flex items-center gap-2 font-display text-lg mb-2">
              <Mail className="w-4 h-4 text-magenta-brand" /> Gmail (Web)
            </div>
            <ol className="text-sm text-muted-foreground space-y-1.5 list-decimal list-inside">
              <li>Click <strong>Copy Animated Signature</strong> above.</li>
              <li>Open Gmail → Settings (gear) → <strong>See all settings</strong> → scroll to <strong>Signature</strong>.</li>
              <li>Click inside your signature box, press <strong>Cmd+V</strong>, and click <strong>Save Changes</strong>.</li>
            </ol>
          </div>

          <div className="bg-card border-2 border-ink rounded-xl p-5">
            <div className="flex items-center gap-2 font-display text-lg mb-2">
              <Sparkles className="w-4 h-4 text-cyan-600" /> Apple Mail (Mac)
            </div>
            <ol className="text-sm text-muted-foreground space-y-1.5 list-decimal list-inside">
              <li>Click <strong>Copy Animated Signature</strong> above.</li>
              <li>Open Mail → Settings → <strong>Signatures</strong> → uncheck &quot;Always match my default message font&quot;.</li>
              <li>Press <strong>Cmd+V</strong> inside your signature editor.</li>
            </ol>
          </div>

          <div className="bg-card border-2 border-ink rounded-xl p-5">
            <div className="flex items-center gap-2 font-display text-lg mb-2">
              <ShieldCheck className="w-4 h-4 text-emerald-600" /> iPhone / iOS Mail
            </div>
            <ol className="text-sm text-muted-foreground space-y-1.5 list-decimal list-inside">
              <li>Open this page on your iPhone and tap <strong>Copy Animated Signature</strong>.</li>
              <li>Go to Settings → Apps → Mail → <strong>Signature</strong> and paste.</li>
              <li>Shake your iPhone and tap <strong>Undo Change Attributes</strong> so formatting stays intact!</li>
            </ol>
          </div>
        </div>
      </section>
    </SiteLayout>
  );
}
