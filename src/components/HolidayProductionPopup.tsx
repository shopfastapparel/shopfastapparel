import { useState, useEffect } from "react";
import { Link, useLocation } from "@tanstack/react-router";
import {
  X,
  Calendar,
  Clock,
  CheckCircle2,
  ArrowRight,
  Snowflake,
  Sparkles,
  Heart,
} from "lucide-react";
import { Button } from "@/components/ui/button";

export const HOLIDAY_POPUP_STORAGE_KEY = "holiday_production_notice_seen_2026_2027";
export const HOLIDAY_POPUP_CLOSED_EVENT = "holiday-production-popup-closed";

// Automatically retires when full production resumes on Monday, Jan 4, 2027 at 12:00 AM EST
export function isHolidayProductionWindowActive(): boolean {
  const resumeTimestamp = new Date("2027-01-04T05:00:00Z").getTime();
  return Date.now() < resumeTimestamp;
}

export function HolidayProductionPopup() {
  const location = useLocation();
  const [isOpen, setIsOpen] = useState(false);

  const isHiddenRoute =
    location.pathname.startsWith("/admin") ||
    location.pathname.startsWith("/login");

  useEffect(() => {
    if (isHiddenRoute || !isHolidayProductionWindowActive()) return;

    const hasSeenNotice = sessionStorage.getItem(HOLIDAY_POPUP_STORAGE_KEY);
    if (!hasSeenNotice) {
      const timer = setTimeout(() => {
        setIsOpen(true);
      }, 350);
      return () => clearTimeout(timer);
    }
  }, [isHiddenRoute]);

  useEffect(() => {
    if (!isOpen) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        handleClose();
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [isOpen]);

  const handleClose = () => {
    setIsOpen(false);
    sessionStorage.setItem(HOLIDAY_POPUP_STORAGE_KEY, "true");
    window.dispatchEvent(new Event(HOLIDAY_POPUP_CLOSED_EVENT));
  };

  if (!isOpen) return null;

  const isOnQuotePage = location.pathname.startsWith("/quote");

  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-labelledby="holiday-production-title"
      className="fixed inset-0 z-[120] flex items-center justify-center p-3 sm:p-6 animate-in fade-in duration-300"
    >
      {/* Backdrop */}
      <div
        className="fixed inset-0 bg-slate-950/75 backdrop-blur-sm transition-opacity"
        onClick={handleClose}
        aria-hidden="true"
      />

      {/* Modal Card */}
      <div className="relative z-[121] w-full max-w-lg bg-card rounded-2xl shadow-2xl border-2 border-border overflow-hidden animate-in zoom-in-95 duration-300 max-h-[90vh] overflow-y-auto">
        {/* Festive Top Header Banner */}
        <div className="relative bg-gradient-to-br from-slate-900 via-emerald-950 to-rose-950 px-5 py-5 sm:px-7 sm:py-6 text-white overflow-hidden">
          {/* Subtle Brand Accent Stripe */}
          <div className="absolute top-0 left-0 right-0 h-1.5 bg-gradient-to-r from-cyan-brand via-magenta-brand to-yellow-brand" />

          {/* Close Button */}
          <button
            onClick={handleClose}
            className="absolute right-3 top-4 text-white/75 hover:text-white hover:bg-white/15 p-2 rounded-full transition-colors z-20"
            aria-label="Close Holiday Production Notice"
          >
            <X className="w-5 h-5" />
          </button>

          <div className="flex items-center gap-4 pr-8">
            <img
              src="/images/mascot/dash_avatar_circle.webp"
              alt="Dash the Cheetah"
              className="w-14 h-14 sm:w-16 sm:h-16 rounded-full border-2 border-yellow-brand/80 shadow-lg shrink-0 bg-white/10 object-cover"
            />
            <div>
              <div className="flex flex-wrap items-center gap-2 mb-1.5">
                <span className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-bold uppercase tracking-wider bg-white/15 text-amber-200 border border-white/20">
                  <Snowflake className="w-3 h-3" />
                  Holiday Schedule
                </span>
                <span className="inline-flex items-center gap-1 text-[11px] font-semibold text-emerald-200">
                  <Sparkles className="w-3 h-3 text-yellow-brand" />
                  Quotes Still Open!
                </span>
              </div>
              <h2
                id="holiday-production-title"
                className="font-display text-xl sm:text-2xl font-bold text-white tracking-tight leading-tight"
              >
                Holiday Season Production Update
              </h2>
            </div>
          </div>
        </div>

        {/* Body Content */}
        <div className="p-5 sm:p-7">
          <p className="text-sm sm:text-base text-muted-foreground mb-5 leading-relaxed">
            Happy Holidays from <strong className="text-foreground">Fast Custom Apparel</strong>! We are operating on{" "}
            <strong className="text-foreground">reduced production</strong> in observance of the holiday season.
          </p>

          {/* Key Schedule Points */}
          <div className="space-y-3.5 bg-muted/65 p-4 sm:p-5 rounded-xl border border-border/80 mb-5 text-sm text-foreground">
            <div className="flex items-start gap-3">
              <div className="p-1.5 rounded-full bg-emerald-500/15 text-emerald-600 mt-0.5 shrink-0">
                <CheckCircle2 className="w-4 h-4" />
              </div>
              <p className="leading-snug">
                <strong className="font-semibold text-foreground">Quotes Remain Open 24/7:</strong> We are still accepting{" "}
                <strong className="font-semibold text-foreground">all quote requests for future orders</strong> so you can lock in pricing, mockups, and your spot in line.
              </p>
            </div>

            <div className="flex items-start gap-3">
              <div className="p-1.5 rounded-full bg-amber-500/15 text-amber-600 mt-0.5 shrink-0">
                <Clock className="w-4 h-4" />
              </div>
              <p className="leading-snug">
                <strong className="font-semibold text-foreground">Order Completion Pause:</strong> No orders will be completed until{" "}
                <strong className="font-semibold text-foreground">after the New Year Holiday</strong>.
              </p>
            </div>

            <div className="flex items-start gap-3">
              <div className="p-1.5 rounded-full bg-cyan-brand/15 text-cyan-brand mt-0.5 shrink-0">
                <Calendar className="w-4 h-4" />
              </div>
              <p className="leading-snug">
                <strong className="font-semibold text-foreground">Full Production Returns:</strong> Normal full-speed production resumes{" "}
                <strong className="font-semibold text-foreground">Monday, January 4, 2027</strong>.
              </p>
            </div>
          </div>

          {/* Warm Holiday Sign-Off */}
          <div className="flex items-center justify-center gap-1.5 text-xs sm:text-sm font-medium text-muted-foreground mb-5 text-center">
            <span>Wishing you a joyful Holiday Season &amp; Happy New Year!</span>
            <Heart className="w-4 h-4 text-magenta-brand fill-magenta-brand inline shrink-0" />
          </div>

          {/* Action Buttons */}
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            <Button
              onClick={handleClose}
              variant="outline"
              className="w-full font-bold border-2 border-ink text-ink hover:bg-ink hover:text-white transition-colors py-2.5"
            >
              Continue Browsing
            </Button>

            {isOnQuotePage ? (
              <Button
                onClick={handleClose}
                className="w-full font-bold bg-magenta-brand hover:bg-magenta-brand/90 text-white shadow-pop py-2.5"
              >
                Start My Future Quote
                <ArrowRight className="w-4 h-4 ml-1.5" />
              </Button>
            ) : (
              <Button
                asChild
                className="w-full font-bold bg-magenta-brand hover:bg-magenta-brand/90 text-white shadow-pop py-2.5"
                onClick={handleClose}
              >
                <Link to="/quote">
                  Request a Quote Now
                  <ArrowRight className="w-4 h-4 ml-1.5" />
                </Link>
              </Button>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

export function HolidayProductionBanner() {
  if (!isHolidayProductionWindowActive()) return null;

  return (
    <section
      aria-label="Holiday Season Production Update"
      className="relative bg-gradient-to-r from-slate-950 via-emerald-950 to-rose-950 text-white border-t-2 border-white/15 overflow-hidden"
    >
      {/* Subtle festive glow */}
      <div className="absolute -left-24 top-1/2 -translate-y-1/2 w-72 h-72 bg-emerald-500/15 rounded-full blur-3xl pointer-events-none" />
      <div className="absolute -right-24 top-1/2 -translate-y-1/2 w-72 h-72 bg-magenta-brand/15 rounded-full blur-3xl pointer-events-none" />

      <div className="relative z-10 mx-auto max-w-7xl px-4 py-6 sm:py-7">
        <div className="rounded-2xl bg-white/[0.06] backdrop-blur-md border border-white/15 p-4 sm:p-6 shadow-xl">
          <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-5">
            {/* Left: Dash + Headline + Summary */}
            <div className="flex items-start sm:items-center gap-4">
              <img
                src="/images/mascot/dash_avatar_circle.webp"
                alt="Dash the Cheetah"
                className="w-12 h-12 sm:w-14 sm:h-14 rounded-full border-2 border-yellow-brand/80 shadow-md shrink-0 bg-white/10 object-cover"
              />
              <div>
                <div className="flex flex-wrap items-center gap-2 mb-1">
                  <span className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-bold uppercase tracking-wider bg-white/15 text-amber-200 border border-white/20">
                    <Snowflake className="w-3 h-3" />
                    Holiday Production Update
                  </span>
                  <span className="inline-flex items-center gap-1 text-xs font-semibold text-emerald-300">
                    <CheckCircle2 className="w-3.5 h-3.5" />
                    Quotes Still Open 24/7
                  </span>
                </div>
                <h2 className="font-display text-lg sm:text-xl md:text-2xl font-bold text-white leading-snug">
                  Reduced Holiday Production — Full Production Returns{" "}
                  <span className="text-yellow-brand">Monday, Jan 4, 2027</span>
                </h2>
                <p className="mt-1 text-xs sm:text-sm text-white/80 max-w-2xl leading-relaxed">
                  We have reduced production in lieu of the holidays. We are still accepting{" "}
                  <strong className="text-white">all quote requests for future orders</strong>, though no orders will be completed until after the New Year Holiday.
                </p>
              </div>
            </div>

            {/* Right: Schedule Pill + CTA */}
            <div className="flex flex-col sm:flex-row lg:flex-col xl:flex-row items-stretch sm:items-center gap-3 shrink-0">
              <div className="flex items-center gap-2 px-3.5 py-2 rounded-xl bg-black/30 border border-white/15 text-xs font-semibold text-white/90">
                <Calendar className="w-4 h-4 text-cyan-brand shrink-0" />
                <span>Full Speed: Jan 4, 2027</span>
              </div>
              <Button
                asChild
                className="font-bold bg-magenta-brand hover:bg-magenta-brand/90 text-white shadow-pop rounded-xl px-5 py-2.5"
              >
                <Link to="/quote">
                  Request a Future Quote
                  <ArrowRight className="w-4 h-4 ml-1.5" />
                </Link>
              </Button>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
