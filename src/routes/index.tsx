import { useEffect, useState } from "react";
import { createFileRoute, Link } from "@tanstack/react-router";
import { useServerFn } from "@tanstack/react-start";
import { listRecentProjects } from "@/lib/projects-admin.functions";
import { motion, useMotionValue, useTransform, useSpring, AnimatePresence } from "framer-motion";
import { Button } from "@/components/ui/button";
import { SiteLayout } from "@/components/SiteLayout";
import { ProductCard } from "@/components/ProductCard";
import { Testimonials } from "@/components/Testimonials";
import { PricingCalculator } from "@/components/PricingCalculator";
import { CompetitorComparison } from "@/components/CompetitorComparison";
import { HolidayProductionBanner } from "@/components/HolidayProductionPopup";
import { APPAREL_STYLES } from "@/lib/apparel";
import { LOCATIONS } from "@/lib/locations";
import {
  Zap,
  Sparkles,
  ShieldCheck,
  Truck,
  Tag,
  Layers,
  PaintBucket,
  Users,
  Gift,
  Star,
  ArrowRight,
  Stethoscope,
  ChefHat,
  Briefcase,
  CheckCircle2,
  Smartphone,
  GraduationCap,
} from "lucide-react";
import heroShirts from "@/assets/hero-shirts.jpg";

export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      {
        title:
          "Fast Custom Apparel | Commercial DTF Printing & Custom T-Shirts",
      },
      {
        name: "description",
        content:
          "Transform your ideas into premium custom apparel with commercial Ultra HD DTF printing. Fast 7–10 day turnaround, free digital mockups, low minimums, and free shipping over $149.",
      },
      { property: "og:title", content: "Fast Custom Apparel | Commercial DTF Printing & Custom T-Shirts" },
      {
        property: "og:description",
        content:
          "Custom apparel and commercial DTF printing done fast. Serving Lawrenceville, Gwinnett County, Atlanta, and shipping nationwide.",
      },
    ],
  }),
  component: HomePage,
});


function TiltImageSlideshow({ images }: { images: {src: string, alt: string}[] }) {
  const [currentIndex, setCurrentIndex] = useState(0);
  const x = useMotionValue(0);
  const y = useMotionValue(0);
  const mouseXSpring = useSpring(x);
  const mouseYSpring = useSpring(y);
  const rotateX = useTransform(mouseYSpring, [-0.5, 0.5], ["10deg", "-10deg"]);
  const rotateY = useTransform(mouseXSpring, [-0.5, 0.5], ["-10deg", "10deg"]);

  useEffect(() => {
    const timer = setInterval(() => {
      setCurrentIndex((prev) => (prev + 1) % images.length);
    }, 4000);
    return () => clearInterval(timer);
  }, [images.length]);

  const handleMouseMove = (e: React.MouseEvent<HTMLDivElement>) => {
    const rect = e.currentTarget.getBoundingClientRect();
    const width = rect.width;
    const height = rect.height;
    const mouseX = e.clientX - rect.left;
    const mouseY = e.clientY - rect.top;
    x.set(mouseX / width - 0.5);
    y.set(mouseY / height - 0.5);
  };

  const handleMouseLeave = () => {
    x.set(0);
    y.set(0);
  };

  return (
    <motion.div
      onMouseMove={handleMouseMove}
      onMouseLeave={handleMouseLeave}
      style={{ rotateY, rotateX, transformStyle: "preserve-3d" }}
      className="relative z-10 perspective-1000 w-full aspect-square md:aspect-[4/3] lg:aspect-square max-w-xs sm:max-w-sm md:max-w-md lg:max-w-lg mx-auto"
    >
      <div className="absolute -inset-10 bg-gradient-to-tr from-cyan-brand/40 to-magenta-brand/40 blur-3xl rounded-full mix-blend-multiply animate-pulse" />
      
      <div style={{ transform: "translateZ(50px)" }} className="relative w-full h-full rounded-2xl shadow-2xl border-4 border-white/10 overflow-hidden bg-ink">
        <AnimatePresence mode="wait">
          <motion.img
            key={currentIndex}
            src={images[currentIndex].src}
            alt={images[currentIndex].alt}
            initial={{ opacity: 0, scale: 1.05 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.8, ease: "easeInOut" }}
            className="absolute inset-0 w-full h-full object-cover"
          />
        </AnimatePresence>
        
        {/* Caption Overlay */}
        <AnimatePresence mode="wait">
          <motion.div
            key={currentIndex}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.5, delay: 0.3 }}
            className="absolute bottom-4 left-4 right-4 bg-ink/80 backdrop-blur-md border border-white/10 rounded-xl p-3 text-center"
          >
            <p className="text-white font-bold text-sm tracking-wide uppercase">
              {images[currentIndex].alt}
            </p>
          </motion.div>
        </AnimatePresence>
      </div>
    </motion.div>
  );
}

function InfiniteMarquee() {
  const services = [
    "High-Quality DTF Printing", "Custom Apparel", "Wholesale Printing", "Promotional Products", "Fast Turnaround", "Local in Lawrenceville", "No Minimums"
  ];
  return (
    <section className="bg-magenta-brand text-white overflow-hidden py-4 border-y-4 border-ink flex items-center relative z-20">
      <style>{`
        @keyframes marquee {
          0% { transform: translateX(0%); }
          100% { transform: translateX(-50%); }
        }
        .animate-marquee {
          animation: marquee 25s linear infinite;
          display: flex;
          white-space: nowrap;
          width: max-content;
        }
        .animate-marquee:hover {
          animation-play-state: paused;
        }
      `}</style>
      <div className="animate-marquee">
        {/* Double the list to create a seamless loop */}
        {[...services, ...services].map((service, i) => (
          <div key={i} className="flex items-center mx-8">
            <span className="font-display text-2xl uppercase tracking-widest">{service}</span>
            <span className="mx-8 text-yellow-brand text-2xl">✦</span>
          </div>
        ))}
      </div>
    </section>
  );
}

function HomePage() {
  const products = APPAREL_STYLES.slice(0, 7);
  const getProjects = useServerFn(listRecentProjects);
  const [projects, setProjects] = useState<any[]>([]);

  useEffect(() => {
    getProjects().then(setProjects).catch(console.error);
  }, [getProjects]);

  const staggerContainer: any = {
    hidden: { opacity: 0 },
    show: {
      opacity: 1,
      transition: { staggerChildren: 0.1 },
    },
  };

  const fadeInUp: any = {
    hidden: { opacity: 0, y: 30 },
    show: { opacity: 1, y: 0, transition: { type: "spring", stiffness: 100, damping: 20 } },
  };

  const fadeInLeft: any = {
    hidden: { opacity: 0, x: -40 },
    show: { opacity: 1, x: 0, transition: { type: "spring", stiffness: 100, damping: 20 } },
  };

  const fadeInRight: any = {
    hidden: { opacity: 0, x: 40 },
    show: { opacity: 1, x: 0, transition: { type: "spring", stiffness: 100, damping: 20 } },
  };

  return (
    <SiteLayout>
      {/* DYNAMIC HERO */}
      <section className="relative bg-ink overflow-hidden text-background">
        <video 
          autoPlay 
          loop 
          muted 
          playsInline 
          poster="/images/hero-poster.webp"
          className="absolute inset-0 w-full h-full object-cover object-[center_35%] sm:object-center transition-all duration-700"
        >
          <source src="/hero-bg.mp4?v=4" type="video/mp4" />
        </video>
        {/* Orientation-adaptive overlay: Top-to-bottom on mobile portrait so press & steam stay visible; Left-to-right on desktop & landscape */}
        <div className="absolute inset-0 bg-gradient-to-b from-ink/80 via-ink/35 to-ink/90 lg:bg-gradient-to-r lg:from-ink/90 lg:via-ink/50 lg:to-transparent pointer-events-none" />
        
        <div className="relative mx-auto max-w-7xl px-4 py-12 sm:py-16 md:py-24 lg:py-32 landscape:py-8 grid lg:grid-cols-2 landscape:grid-cols-2 gap-10 lg:gap-16 landscape:gap-8 items-center">
          <motion.div variants={staggerContainer} initial="hidden" animate="show" className="relative z-10">
            <motion.div variants={fadeInUp} className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-white/10 backdrop-blur-md text-cyan-brand text-xs font-bold uppercase tracking-widest mb-4 sm:mb-6 border border-white/20">
              <span className="relative flex h-2 w-2">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-magenta-brand opacity-75"></span>
                <span className="relative inline-flex rounded-full h-2 w-2 bg-magenta-brand"></span>
              </span>
              Lawrenceville's Premier Print Shop
            </motion.div>
            
            <motion.h1 variants={fadeInUp} className="font-display text-4xl sm:text-5xl md:text-6xl lg:text-[5.5rem] leading-[0.98] sm:leading-[0.95] tracking-tight mb-4 sm:mb-6">
              Custom Apparel. <br />
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-cyan-brand via-magenta-brand to-yellow-brand animate-pulse">
                Created Fast.
              </span>
            </motion.h1>
            
            <motion.p variants={fadeInUp} className="mt-4 sm:mt-6 text-base sm:text-lg md:text-xl text-background/85 max-w-xl font-light leading-relaxed">
              From family reunions and youth sports to massive corporate orders, we print vibrant, full-color custom apparel for every occasion. No minimums, no setup fees, just premium quality shirts delivered in days.
            </motion.p>
            
            <motion.div variants={fadeInUp} className="mt-6 sm:mt-10 flex flex-wrap gap-3 sm:gap-4">
              <Button asChild size="lg" className="sm:h-14 sm:px-8 sm:text-lg shadow-[0_0_40px_-10px_rgba(236,72,153,0.5)] border border-magenta-brand bg-magenta-brand hover:bg-magenta-brand/90 text-white font-bold rounded-xl">
                <Link to="/designer">
                  <Sparkles className="mr-2 h-4 w-4 sm:h-5 sm:w-5 text-yellow-brand" /> Launch Design Studio
                </Link>
              </Button>
              <Button asChild size="lg" className="sm:h-14 sm:px-8 sm:text-lg bg-white/10 hover:bg-white text-white hover:text-ink border-2 border-white/50 hover:border-white font-bold rounded-xl transition-all shadow-sm">
                <Link to="/quote">Get A Quick Quote</Link>
              </Button>
            </motion.div>
            
            <motion.div variants={fadeInUp} className="mt-6 sm:mt-10 flex flex-wrap items-center gap-3 sm:gap-4">
              <div className="inline-flex items-center gap-2.5 bg-white/10 backdrop-blur-md border border-white/20 rounded-2xl px-3 py-1.5 shadow-sm">
                <img
                  src="/images/mascot/dash_avatar_circle.webp"
                  alt="Dash the Cheetah"
                  className="w-8 h-8 rounded-full border-2 border-cyan-brand shadow-xs shrink-0"
                />
                <div>
                  <p className="text-xs font-bold text-white flex items-center gap-1 leading-tight">
                    <Zap className="h-3 w-3 text-yellow-brand fill-yellow-brand" />
                    7–10 Business Days (Often Even Sooner!) • Powered by Dash
                  </p>
                  <p className="text-[10px] text-white/70">Metro Atlanta Pickup &amp; Express Delivery</p>
                </div>
              </div>

              <div className="flex flex-wrap gap-x-4 sm:gap-x-6 gap-y-2 text-xs sm:text-sm font-medium text-background/70">
                <span className="flex items-center gap-1.5">
                  <ShieldCheck className="h-4 w-4 sm:h-5 sm:w-5 text-cyan-brand" /> 100% Satisfaction
                </span>
                <span className="flex items-center gap-1.5">
                  <Star className="h-4 w-4 sm:h-5 sm:w-5 text-magenta-brand" /> 5-Star Rated
                </span>
              </div>
            </motion.div>
          </motion.div>

          {/* DYNAMIC 3D IMAGE */}
          <motion.div
            initial={{ opacity: 0, scale: 0.8 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ type: "spring", stiffness: 50, delay: 0.2 }}
            className="relative perspective-1000 w-full mt-6 lg:mt-0 landscape:mt-0"
          >
            <TiltImageSlideshow images={[
              { src: "/images/hero_family.webp", alt: "Family Reunions" },
              { src: "/images/hero_company.webp", alt: "Company Uniforms" },
              { src: "/images/hero_volunteer.webp", alt: "Volunteer Teams" },
              { src: "/images/hero_daycare.webp", alt: "Daycare & Schools" },
              { src: "/images/hero_sports.webp", alt: "Youth & Adult Sports" },
              { src: "/images/hero_vacations.webp", alt: "Family Vacations" },
              { src: "/images/hero_scrubs.webp", alt: "Medical Scrubs" }
            ]} />
          </motion.div>
        </div>
      </section>

      {/* HOLIDAY SEASON PRODUCTION NOTICE */}
      <HolidayProductionBanner />

      {/* INFINITE SCROLLING MARQUEE */}
      <InfiniteMarquee />

      {/* Volume Pricing Banner */}
      <section className="bg-ink text-background py-10 border-b-2 border-background shadow-sm relative overflow-hidden">
        {/* Subtle decorative background elements */}
        <div className="absolute top-0 right-0 -mr-20 -mt-20 w-64 h-64 bg-magenta-brand/10 rounded-full blur-3xl pointer-events-none" />
        <div className="absolute bottom-0 left-0 -ml-20 -mb-20 w-64 h-64 bg-cyan-brand/10 rounded-full blur-3xl pointer-events-none" />
        
        <div className="mx-auto max-w-7xl px-4 relative z-10">
          <div className="flex flex-col lg:flex-row items-center justify-between gap-8 lg:gap-12">
            <div className="max-w-md text-center lg:text-left">
              <h2 className="font-display text-3xl md:text-4xl text-yellow-brand leading-tight">
                Unlock Volume Pricing
              </h2>
              <p className="mt-3 text-background/80 font-medium">
                The more you print, the more you save. Our automated bulk discounts are built directly into your quote for maximum transparency.
              </p>
            </div>
            
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 md:gap-4 w-full lg:w-auto flex-grow">
              {[
                { qty: "12+", discount: "5% Off", icon: Tag },
                { qty: "24+", discount: "10% Off", icon: Layers },
                { qty: "50+", discount: "15% Off", icon: Zap },
                { qty: "100+", discount: "20% Off", icon: Truck },
              ].map((tier, i) => (
                <div key={i} className="bg-background/5 border border-background/20 rounded-xl p-4 flex flex-col items-center justify-center text-center backdrop-blur-sm transition-transform hover:-translate-y-1 hover:bg-background/10 hover:border-cyan-brand/50 group">
                  <tier.icon className="h-6 w-6 text-cyan-brand mb-2 group-hover:scale-110 transition-transform" />
                  <span className="text-xl md:text-2xl font-display text-background leading-none">{tier.discount}</span>
                  <span className="text-xs font-bold uppercase tracking-wider text-magenta-brand mt-1.5">{tier.qty} Shirts</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </section>

      {/* DASH SPEED & TURNAROUND BANNER */}
      <section className="bg-ink text-background py-14 border-b-4 border-ink relative overflow-hidden">
        <div className="absolute inset-0 bg-gradient-to-r from-cyan-brand/10 via-magenta-brand/10 to-yellow-brand/10 pointer-events-none" />
        <div className="mx-auto max-w-7xl px-4 relative z-10">
          <div className="grid md:grid-cols-12 gap-8 lg:gap-12 items-center">
            <div className="md:col-span-5 flex justify-center">
              <motion.img
                src="/images/mascot/dash_sprint.webp"
                alt="Dash the Cheetah sprinting with CMYK ink trails"
                className="w-64 sm:w-72 md:w-full max-w-xs h-auto drop-shadow-[0_10px_25px_rgba(0,229,255,0.25)] hover:scale-105 transition-transform duration-300"
                initial={{ opacity: 0, x: -30 }}
                whileInView={{ opacity: 1, x: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.6 }}
              />
            </div>
            <div className="md:col-span-7 space-y-4 text-center md:text-left">
              <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-yellow-brand text-ink text-xs font-bold uppercase tracking-widest border border-yellow-brand/50">
                <Zap className="w-4 h-4 fill-ink" /> The Fast Apparel Promise
              </div>
              <h2 className="font-display text-3xl sm:text-4xl lg:text-5xl text-white tracking-tight leading-tight">
                Speed is in our name. <span className="text-yellow-brand">7–10 Business Day Turnaround</span> Guaranteed.
              </h2>
              <p className="text-white/80 text-base md:text-lg max-w-2xl leading-relaxed">
                No waiting weeks for your custom shirts. Standard orders roll off our presses in 7–10 business days—though if Dash gets his way on the production floor, <span className="text-yellow-brand font-semibold underline decoration-wavy decoration-magenta-brand underline-offset-4">often times even sooner!</span> 😉 Powered by industrial high-definition DTF print technology right here in Lawrenceville, GA, Dash and our production crew fulfill orders with uncompromising color vibrancy and dependable turnaround.
              </p>
              <div className="flex flex-wrap items-center justify-center md:justify-start gap-4 pt-2">
                <Button asChild size="lg" className="bg-yellow-brand text-ink hover:bg-white font-bold border-2 border-ink shadow-pop">
                  <Link to="/designer">
                    <Sparkles className="mr-2 h-4 w-4 text-magenta-brand" /> Launch Design Studio
                  </Link>
                </Button>
                <Button asChild size="lg" className="bg-white/10 hover:bg-white text-white hover:text-ink border-2 border-white/60 hover:border-white font-bold shadow-sm transition-all">
                  <Link to="/turnaround-time">
                    View Live Shipping Map ➔
                  </Link>
                </Button>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* SERVICES */}
      <section className="mx-auto max-w-7xl px-4 py-20 overflow-hidden">
        <motion.div
          initial="hidden"
          whileInView="show"
          viewport={{ once: true, margin: "-100px" }}
          variants={fadeInLeft}
          className="max-w-2xl mb-12"
        >
          <p className="text-sm font-bold uppercase tracking-[0.2em] text-magenta-brand">
            What we print
          </p>
          <h2 className="mt-2 font-display text-4xl md:text-5xl">
            Custom apparel for every Atlanta business, team, and event.
          </h2>
        </motion.div>
        <motion.div
          variants={staggerContainer}
          initial="hidden"
          whileInView="show"
          viewport={{ once: true, margin: "-50px" }}
          className="grid md:grid-cols-3 gap-6"
        >
          {[
            {
              icon: PaintBucket,
              title: "Custom DTF T-Shirt Printing",
              desc: "Full-color DTF transfers with low minimums. Premium quality on Gildan, Bella+Canvas, Next Level and more.",
              to: "/services/custom-tshirts" as const,
              color: "bg-cyan-brand",
            },
            {
              icon: Users,
              title: "Team & Bulk Orders",
              desc: "Schools, sports teams, churches, corporate. Volume pricing with the fastest Atlanta turnaround.",
              to: "/services/team-bulk" as const,
              color: "bg-magenta-brand",
            },
            {
              icon: Gift,
              title: "Promotional Products",
              desc: "Branded swag, giveaways, hats, drinkware. Perfect for events, marketing, and corporate gifts.",
              to: "/services/promotional-products" as const,
              color: "bg-yellow-brand",
            },
            {
              icon: Stethoscope,
              title: "Scrubs & Medical Uniforms",
              desc: "Premium, comfortable medical apparel customized with your clinic or hospital's logo.",
              to: "/quote" as const,
              color: "bg-cyan-brand",
            },
            {
              icon: ChefHat,
              title: "Chef Uniforms & Aprons",
              desc: "Durable, high-quality culinary wear designed to withstand the heat of the kitchen.",
              to: "/quote" as const,
              color: "bg-magenta-brand",
            },
            {
              icon: Briefcase,
              title: "Polos & Business Apparel",
              desc: "Professional corporate wear that elevates your brand in the office or at trade shows.",
              to: "/quote" as const,
              color: "bg-yellow-brand",
            },
          ].map((s) => (
            <motion.div key={s.title} variants={fadeInUp}>
              <Link
                to={s.to}
                className="group block bg-card border-2 border-ink rounded-xl p-6 hover:shadow-pop transition-all hover:-translate-y-1 h-full"
              >
                <div className={`h-12 w-12 rounded-lg grid place-items-center ${s.color} mb-5 group-hover:scale-110 transition-transform`}>
                  <s.icon className="h-6 w-6 text-ink" />
                </div>
                <h3 className="font-display text-2xl">{s.title}</h3>
                <p className="mt-2 text-muted-foreground">{s.desc}</p>
                <span className="mt-4 inline-flex items-center text-sm font-semibold group-hover:text-magenta-brand">
                  Learn more <ArrowRight className="ml-1 h-4 w-4 group-hover:translate-x-1 transition-transform" />
                </span>
              </Link>
            </motion.div>
          ))}
        </motion.div>
      </section>

      {/* FEATURED SPECIALS (T-SHIRT BUNDLE & CLASS OF 2027 GRADUATION) */}
      <section className="bg-ink border-y border-ink py-16">
        <div className="mx-auto max-w-7xl px-4">
          <div className="text-center max-w-3xl mx-auto mb-12">
            <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-yellow-brand text-ink text-xs font-bold uppercase tracking-widest mb-3 border border-yellow-brand/40 shadow-sm">
              <Zap className="w-4 h-4 fill-ink" /> Featured Specials &amp; Bundles
            </div>
            <h2 className="font-display text-3xl sm:text-4xl md:text-5xl text-white tracking-tight">
              Unbeatable Custom Bundles &amp; <span className="text-yellow-brand">Graduation Gear.</span>
            </h2>
            <p className="text-white/75 text-base md:text-lg mt-3">
              Lock in wholesale tee bundle pricing or design Class of 2027 graduation sashes and matching family tees—with zero hidden setup fees.
            </p>
          </div>

          <div className="grid lg:grid-cols-2 gap-8 items-stretch">
            {/* DEAL 1: $9 TEE DEAL */}
            <motion.div
              initial="hidden"
              whileInView="show"
              viewport={{ once: true }}
              variants={fadeInRight}
              className="bg-card/10 backdrop-blur-sm border-2 border-white/15 rounded-2xl p-6 sm:p-8 flex flex-col justify-between hover:border-yellow-brand/60 transition-all relative overflow-hidden group shadow-2xl"
            >
              <div>
                <div className="flex items-center justify-between gap-2 mb-4">
                  <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-yellow-brand/20 text-yellow-brand text-xs font-bold uppercase tracking-wider border border-yellow-brand/30">
                    <Zap className="w-3.5 h-3.5" /> The FAST Deal
                  </span>
                  <span className="text-xs font-semibold text-white/60">24 Shirts for $216</span>
                </div>

                <div className="relative mb-6 rounded-xl overflow-hidden border-2 border-white/10">
                  <img 
                    src="/images/deals/fast_deal_variation1_stack.webp" 
                    alt="The $9 FAST Deal - 24 Custom Shirts" 
                    className="w-full aspect-[16/10] object-cover group-hover:scale-105 transition-transform duration-300"
                  />
                  <div className="absolute top-3 right-3 bg-yellow-brand text-ink font-display text-2xl px-3 py-1 rounded-full border-2 border-ink shadow-md">
                    $9/ea
                  </div>
                </div>

                <h3 className="font-display text-2xl sm:text-3xl text-white mb-2">
                  Gildan Softstyle <span className="text-yellow-brand">$9 Custom Tees</span>
                </h3>
                <p className="text-white/80 text-sm sm:text-base mb-6 leading-relaxed">
                  24 ultra-soft ring-spun cotton t-shirts in Black, White, or Heather Grey with your full-color DTF print. Perfect for small businesses, events, and brand merch.
                </p>

                <ul className="space-y-2.5 mb-8 text-sm text-white/90">
                  <li className="flex items-center gap-2">
                    <CheckCircle2 className="w-4 h-4 text-cyan-brand flex-shrink-0" />
                    <span><strong>24 Premium Softstyle Tees</strong> (Sizes S–XL)</span>
                  </li>
                  <li className="flex items-center gap-2">
                    <CheckCircle2 className="w-4 h-4 text-cyan-brand flex-shrink-0" />
                    <span><strong>Full-Color DTF Print</strong> Included (Front or Back)</span>
                  </li>
                  <li className="flex items-center gap-2">
                    <CheckCircle2 className="w-4 h-4 text-cyan-brand flex-shrink-0" />
                    <span><strong>Zero Setup Fees</strong> & Free US / Atlanta Shipping</span>
                  </li>
                </ul>
              </div>

              <Button asChild size="lg" className="w-full shadow-[4px_4px_0px_0px_#1a1a2e] border-2 border-ink bg-yellow-brand text-ink hover:bg-white text-base font-bold h-13">
                <Link to="/landing/bundle-deal">
                  Claim $9 Tee Deal <ArrowRight className="ml-2 w-5 h-5" />
                </Link>
              </Button>
            </motion.div>

            {/* DEAL 2: CLASS OF 2027 GRADUATION SASHES & TEES */}
            <motion.div
              initial="hidden"
              whileInView="show"
              viewport={{ once: true }}
              variants={fadeInLeft}
              className="bg-card/10 backdrop-blur-sm border-2 border-magenta-brand/40 rounded-2xl p-6 sm:p-8 flex flex-col justify-between hover:border-magenta-brand/80 transition-all relative overflow-hidden group shadow-2xl"
            >
              <div>
                <div className="flex items-center justify-between gap-2 mb-4">
                  <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-magenta-brand/20 text-magenta-brand text-xs font-bold uppercase tracking-wider border border-magenta-brand/40">
                    <GraduationCap className="w-3.5 h-3.5" /> Class of 2027 Graduation
                  </span>
                  <span className="text-xs font-semibold text-yellow-brand">Sashes from $29 • No Minimums</span>
                </div>

                <div className="relative mb-6 rounded-xl overflow-hidden border-2 border-magenta-brand/30 bg-white aspect-[16/10]">
                  <div className="grid grid-cols-3 gap-2 p-2.5 h-full items-center">
                    <div className="relative h-full rounded-lg bg-slate-50 border border-slate-200 overflow-hidden flex flex-col items-center justify-center p-1.5">
                      <img
                        src="/images/graduation/style-7-electric-collage.webp"
                        alt="Electric Photo Collage Custom Graduation Sash"
                        className="w-full h-full object-contain group-hover:scale-105 transition-transform duration-300"
                      />
                      <span className="absolute bottom-1.5 left-1.5 right-1.5 bg-ink/85 text-white text-[10px] font-bold uppercase tracking-wider text-center py-0.5 rounded">
                        Photo Sashes
                      </span>
                    </div>
                    <div className="relative h-full rounded-lg bg-slate-50 border border-slate-200 overflow-hidden flex flex-col items-center justify-center p-1.5">
                      <img
                        src="/images/graduation/style-8-brushstroke-spirit.webp"
                        alt="Brushstroke Spirit Custom Graduation Stole"
                        className="w-full h-full object-contain group-hover:scale-105 transition-transform duration-300"
                      />
                      <span className="absolute bottom-1.5 left-1.5 right-1.5 bg-ink/85 text-white text-[10px] font-bold uppercase tracking-wider text-center py-0.5 rounded">
                        Spirit Stoles
                      </span>
                    </div>
                    <div className="relative h-full rounded-lg bg-slate-50 border border-slate-200 overflow-hidden flex flex-col items-center justify-center p-1.5">
                      <img
                        src="/images/apparel/gildan-64000.jpg"
                        alt="Custom Class of 2027 Graduation Family Tees"
                        className="w-full h-full object-contain group-hover:scale-105 transition-transform duration-300"
                      />
                      <span className="absolute bottom-1.5 left-1.5 right-1.5 bg-magenta-brand text-white text-[10px] font-bold uppercase tracking-wider text-center py-0.5 rounded">
                        Grad Tees
                      </span>
                    </div>
                  </div>
                  <div className="absolute top-3 right-3 bg-magenta-brand text-white font-display text-lg sm:text-xl px-3 py-1 rounded-full border-2 border-ink shadow-md">
                    Sashes $29+
                  </div>
                </div>

                <h3 className="font-display text-2xl sm:text-3xl text-white mb-2">
                  Custom Graduation <span className="text-magenta-brand">Sashes &amp; Tees</span>
                </h3>
                <p className="text-white/80 text-sm sm:text-base mb-6 leading-relaxed">
                  Walk the stage in a custom 70&quot; glossy satin graduation sash or stole—and outfit Mom, Dad, and the entire grad crew in matching Class of 2027 tees, senior hoodies, and crewnecks.
                </p>

                <ul className="space-y-2.5 mb-8 text-sm text-white/90">
                  <li className="flex items-center gap-2">
                    <CheckCircle2 className="w-4 h-4 text-magenta-brand flex-shrink-0" />
                    <span><strong>70&quot; Custom Sashes &amp; Stoles</strong> — 9 Photo, Heritage &amp; Classic Styles</span>
                  </li>
                  <li className="flex items-center gap-2">
                    <CheckCircle2 className="w-4 h-4 text-magenta-brand flex-shrink-0" />
                    <span><strong>Matching Graduation Tees</strong> — Full-Color Ultra HD DTF (Youth XS–5XL)</span>
                  </li>
                  <li className="flex items-center gap-2">
                    <CheckCircle2 className="w-4 h-4 text-magenta-brand flex-shrink-0" />
                    <span><strong>No Minimums &amp; Free Digital Proof</strong> — Free Photo Background Removal</span>
                  </li>
                </ul>
              </div>

              <Button asChild size="lg" className="w-full shadow-[4px_4px_0px_0px_#1a1a2e] border-2 border-ink bg-magenta-brand text-white hover:bg-white hover:text-ink text-base font-bold h-13">
                <Link to="/services/graduation">
                  Shop Graduation Sashes &amp; Tees <ArrowRight className="ml-2 w-5 h-5" />
                </Link>
              </Button>
            </motion.div>
          </div>
        </div>
      </section>

      {/* FAMILY TEES & GROUP COLLECTOR TOOL SUBLET */}
      <section className="bg-gradient-to-b from-magenta-brand/10 via-background to-cyan-brand/5 border-t border-magenta-brand/20 py-20">
        <div className="mx-auto max-w-7xl px-4">
          <div className="grid lg:grid-cols-12 gap-12 items-center">
            {/* Left Column: Family Matching Tees & Group Tool Hook */}
            <motion.div
              initial="hidden"
              whileInView="show"
              viewport={{ once: true }}
              variants={fadeInLeft}
              className="lg:col-span-6"
            >
              <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-magenta-brand/15 text-magenta-brand text-xs font-bold uppercase tracking-wider mb-4 border border-magenta-brand/20">
                <Users className="w-3.5 h-3.5" /> Family & Group Events
              </div>
              <h2 className="font-display text-3xl md:text-4xl lg:text-5xl leading-tight text-ink">
                Matching tees for reunions, vacations & milestones.
              </h2>
              <p className="mt-4 text-foreground/80 text-base md:text-lg leading-relaxed">
                Bring the family together in style. We craft vibrant custom apparel for family reunions, cruise trips, and milestone birthdays—printed with ultra-soft DTF and zero color limits.
              </p>

              {/* Group Size Collector Feature Highlight Box */}
              <div className="mt-6 bg-card border-2 border-ink rounded-2xl p-5 shadow-pop relative overflow-hidden">
                <div className="flex items-start gap-4">
                  <div className="w-12 h-12 rounded-xl bg-yellow-brand text-ink flex items-center justify-center flex-shrink-0 border-2 border-ink shadow-sm">
                    <Smartphone className="w-6 h-6" />
                  </div>
                  <div>
                    <span className="inline-block text-[11px] font-extrabold uppercase tracking-wider text-magenta-brand bg-magenta-brand/10 px-2 py-0.5 rounded-full mb-1">
                      Free With Your Order
                    </span>
                    <h3 className="font-display font-bold text-lg text-foreground leading-snug">
                      Exclusive Family & Group Size Collector Tool
                    </h3>
                    <p className="text-xs md:text-sm text-muted-foreground mt-1 leading-relaxed">
                      Stop chasing sizes in messy group chats! We give you a private link to text your members. Everyone picks their own shirt style, size (2T to 4XL), and custom back name—auto-tallied in your live dashboard.
                    </p>
                  </div>
                </div>

                <div className="mt-4 pt-3 border-t border-ink/10 flex flex-wrap items-center gap-3">
                  <Button asChild size="sm" className="bg-yellow-brand hover:bg-yellow-brand/90 text-ink font-bold border-2 border-ink shadow-sm text-xs h-10 px-4">
                    <Link to="/group/demo">
                      Try Interactive Demo ➔
                    </Link>
                  </Button>
                  <Button asChild variant="outline" size="sm" className="border-2 border-ink text-ink font-bold hover:bg-ink hover:text-white transition-colors text-xs h-10 px-4">
                    <Link to="/services/family-tees">Explore Family Tees</Link>
                  </Button>
                </div>
              </div>
            </motion.div>

            {/* Right Column: Visual Showcase & Snapshot */}
            <motion.div
              initial="hidden"
              whileInView="show"
              viewport={{ once: true }}
              variants={fadeInRight}
              className="lg:col-span-6 space-y-4"
            >
              {/* Infographic Snapshot Card */}
              <div className="relative rounded-2xl border-2 border-ink overflow-hidden shadow-pop bg-ink group">
                <Link to="/group/demo" className="block relative">
                  <img 
                    src="/images/family-tees/family-collector-tool.webp" 
                    alt="Fast Apparel Family & Group Size Collector Tool with feature callouts" 
                    className="w-full h-auto object-cover transition-transform duration-500 group-hover:scale-[1.02]"
                    loading="lazy"
                  />
                  <div className="absolute inset-0 bg-ink/30 opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center backdrop-blur-xs">
                    <span className="bg-yellow-brand text-ink font-bold px-4 py-2 rounded-xl border-2 border-ink shadow-pop text-sm inline-flex items-center gap-2">
                      <Sparkles className="w-4 h-4 text-magenta-brand" /> Click to Test Live Demo
                    </span>
                  </div>
                </Link>
              </div>

              {/* Matching Photos Preview */}
              <div className="grid grid-cols-2 gap-4">
                <div className="rounded-xl border-2 border-ink overflow-hidden shadow-sm aspect-video bg-card">
                  <img 
                    src="/images/family-tees/reunion.webp" 
                    alt="Family Reunion Shirts" 
                    className="w-full h-full object-cover"
                  />
                </div>
                <div className="rounded-xl border-2 border-ink overflow-hidden shadow-sm aspect-video bg-card">
                  <img 
                    src="/images/family-tees/vacation.webp" 
                    alt="Family Vacation Matching Shirts" 
                    className="w-full h-full object-cover"
                  />
                </div>
              </div>
            </motion.div>
          </div>
        </div>
      </section>

      {/* PRODUCTS */}
      <section className="bg-muted/40 border-y">
        <div className="mx-auto max-w-7xl px-4 py-20">
          <div className="flex items-end justify-between mb-10">
            <div>
              <p className="text-sm font-bold uppercase tracking-[0.2em] text-cyan-brand">
                Shop blanks & packages
              </p>
              <h2 className="mt-2 font-display text-4xl md:text-5xl">Popular products</h2>
            </div>
            <Button asChild variant="outline" className="hidden md:inline-flex border-2 border-ink text-ink font-bold hover:bg-ink hover:text-white transition-colors">
              <Link to="/shop">View all</Link>
            </Button>
          </div>
          <div className="grid lg:grid-cols-4 gap-8">
            <div className="lg:col-span-3">
              <div className="grid grid-cols-2 md:grid-cols-3 gap-5">
                {/* Static Card for FAST Deal */}
                <Link
                  to="/landing/bundle-deal"
                  className="group block bg-card border-2 border-magenta-brand rounded-xl overflow-hidden shadow-sm hover:shadow-pop hover:-translate-y-1 transition-all relative"
                >
                  <div className="aspect-square bg-muted overflow-hidden relative">
                    <img
                      src="/images/apparel/gildan-bundle.webp"
                      alt="FAST Deal Bundle"
                      loading="lazy"
                      className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                    />
                    <div className="absolute top-3 left-3 bg-yellow-brand text-ink font-bold text-[10px] uppercase tracking-wider px-2 py-0.5 rounded border border-ink shadow-sm flex items-center gap-1">
                      <Zap className="w-3 h-3" /> The FAST Deal
                    </div>
                    <div className="absolute top-3 right-3 font-bold text-[10px] uppercase tracking-wider px-2 py-0.5 rounded border border-ink shadow-sm bg-magenta-brand text-background">
                      Special
                    </div>
                  </div>
                  <div className="p-4 flex flex-col flex-grow">
                    <p className="text-xs text-magenta-brand font-semibold mb-1">Bundle of 24 Shirts</p>
                    <h3 className="font-display text-base leading-snug line-clamp-2">Premium Custom Gildan Softstyle Package</h3>
                    <div className="mt-auto pt-3 flex items-center justify-between">
                      <span className="text-xs text-ink font-bold uppercase tracking-wider group-hover:underline">
                        View Details →
                      </span>
                      <span className="text-xs font-bold text-cyan-brand whitespace-nowrap bg-cyan-brand/10 px-2 py-1 rounded">
                        $9.00 / shirt
                      </span>
                    </div>
                  </div>
                </Link>

                {products.slice(0, 5).map((p) => (
                  <ProductCard key={p.id} product={p} />
                ))}
              </div>
            </div>
            
            <div className="lg:col-span-1">
              <PricingCalculator baseCost={3.50} productId="gildan-64000" allowProductSelect={true} />
            </div>
          </div>
        </div>
      </section>

      {/* WHY CHOOSE FAST APPAREL VS NATIONAL PRINTERS */}
      <CompetitorComparison />

      {/* LOCATIONS */}
      <section className="mx-auto max-w-7xl px-4 py-20 overflow-hidden">
        <motion.div
          initial="hidden"
          whileInView="show"
          viewport={{ once: true, margin: "-100px" }}
          variants={fadeInLeft}
          className="max-w-2xl mb-10"
        >
          <p className="text-sm font-bold uppercase tracking-[0.2em] text-yellow-brand">
            Serving metro Atlanta
          </p>
          <h2 className="mt-2 font-display text-4xl md:text-5xl">Local custom printing, fast.</h2>
          <p className="mt-4 text-muted-foreground">
            Free mockups and reliable 7–10 business day turnaround (often times even sooner!) across the metro Atlanta area.
          </p>
        </motion.div>
        <motion.div
          variants={staggerContainer}
          initial="hidden"
          whileInView="show"
          viewport={{ once: true, margin: "-50px" }}
          className="grid sm:grid-cols-2 md:grid-cols-3 gap-4"
        >
          {LOCATIONS.map((l) => (
            <motion.div key={l.slug} variants={fadeInUp}>
              <Link
                to="/locations/$slug"
                params={{ slug: l.slug }}
                className="block group bg-card border-2 border-ink rounded-xl p-5 hover:bg-ink hover:text-background hover:-translate-y-1 hover:shadow-pop transition-all"
              >
                <div className="flex items-center justify-between">
                  <h3 className="font-display text-xl">
                    {l.city}, {l.state}
                  </h3>
                  <ArrowRight className="h-4 w-4 group-hover:translate-x-1 transition-transform" />
                </div>
                <p className="mt-1 text-xs font-semibold uppercase tracking-wider opacity-70 group-hover:text-yellow-brand transition-colors">{l.region}</p>
              </Link>
            </motion.div>
          ))}
        </motion.div>
      </section>

            {/* ONLINE DESIGN STUDIO SHOWCASE BANNER */}
      <section className="bg-gradient-to-r from-yellow-brand/20 via-magenta-brand/15 to-cyan-brand/20 border-y-4 border-ink py-16">
        <div className="mx-auto max-w-7xl px-4 grid lg:grid-cols-12 gap-10 items-center">
          <div className="lg:col-span-7 space-y-5">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-ink text-yellow-brand text-xs font-bold uppercase tracking-wider">
              <Sparkles className="w-3.5 h-3.5" /> New Interactive Feature
            </div>
            <h2 className="font-display text-4xl md:text-5xl text-ink leading-tight">
              Design Your Custom Shirts Online in Real-Time.
            </h2>
            <p className="text-muted-foreground text-lg">
              Upload your logos, add custom collegiate text, choose your apparel blank & color, and see instant live pricing. Save and submit your design to receive a print-ready digital proof within 24 hours.
            </p>
            <div className="flex flex-wrap gap-4 pt-2">
              <Button asChild size="lg" className="shadow-pop border-2 border-ink bg-ink text-background hover:bg-ink/90 font-bold text-base h-13 px-8">
                <Link to="/designer">
                  Open Design Studio <ArrowRight className="ml-2 w-5 h-5" />
                </Link>
              </Button>
            </div>
          </div>
          <div className="lg:col-span-5 flex justify-center">
            <div className="relative border-4 border-ink rounded-2xl bg-card p-6 shadow-pop-lg max-w-sm w-full rotate-2 hover:rotate-0 transition-transform text-center">
              <div className="absolute -top-3 -right-3 bg-magenta-brand text-white text-xs font-bold px-3 py-1 rounded-full uppercase tracking-wider shadow">
                Meet Dash
              </div>
              <img
                src="/images/mascot/dash_holding_shirt.webp"
                alt="Dash the Cheetah holding custom Fast Apparel shirt"
                className="w-56 h-auto mx-auto drop-shadow-md mb-4"
              />
              <div className="flex items-center justify-between text-xs font-bold text-ink bg-muted/40 p-2.5 rounded-lg border border-ink/10">
                <span>Front &amp; Back Safe Zones</span>
                <span className="text-cyan-brand">Live 300 DPI Proofs</span>
              </div>
            </div>
          </div>
        </div>
      </section>

      <Testimonials dynamicProjects={projects} />

      {/* TESTIMONIAL CTA */}
      <section className="bg-ink text-background">
        <div className="mx-auto max-w-7xl px-4 py-20 grid md:grid-cols-2 gap-10 items-center">
          <div>
            <Star className="h-8 w-8 text-yellow-brand mb-4" />
            <h2 className="font-display text-4xl md:text-5xl leading-tight">
              Ready for your next print run?
            </h2>
            <p className="mt-4 text-background/80 max-w-lg">
              Tell us what you need. We'll send you a free mockup and quote within 24 hours.
            </p>
            <div className="mt-6 flex flex-wrap gap-3">
              <Button asChild size="lg" className="bg-yellow-brand text-ink hover:bg-yellow-brand/90">
                <Link to="/quote">Start Free Quote</Link>
              </Button>
              <Button
                asChild
                size="lg"
                className="bg-white/10 hover:bg-white text-white hover:text-ink border-2 border-white/50 hover:border-white font-bold transition-all shadow-sm"
              >
                <Link to="/contact">Contact Us</Link>
              </Button>
            </div>
          </div>
          <div className="grid grid-cols-3 gap-3">
            <div className="aspect-square rounded-xl bg-cyan-brand" />
            <div className="aspect-square rounded-xl bg-magenta-brand mt-6" />
            <div className="aspect-square rounded-xl bg-yellow-brand" />
          </div>
        </div>
      </section>
    </SiteLayout>
  );
}
