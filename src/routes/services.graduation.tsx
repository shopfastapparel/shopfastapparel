import { useState, useRef, useEffect } from "react";
import { createFileRoute, Link } from "@tanstack/react-router";
import { useServerFn } from "@tanstack/react-start";
import ReCAPTCHA from "react-google-recaptcha";
import { toast } from "sonner";
import {
  GraduationCap,
  Sparkles,
  CheckCircle2,
  Upload,
  Trash2,
  Send,
  Shirt,
  Users,
  Clock,
  ShieldCheck,
  Palette,
  Camera,
  ChevronDown,
  Smartphone,
  Layers,
  Award,
  ZoomIn,
  X,
} from "lucide-react";
import { SiteLayout } from "@/components/SiteLayout";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea";
import { PricingCalculator } from "@/components/PricingCalculator";
import { APPAREL_STYLES } from "@/lib/apparel";
import { submitQuoteRequest } from "@/lib/quote.functions";
import { supabase } from "@/integrations/supabase/client";
import { PRIMARY_PHONE } from "@/lib/locations";

type StoleCategory = "all" | "photo" | "classic" | "heritage";
type ShirtCategory = "all" | "photo-family" | "streetwear" | "aesthetic";

type GradShirtStyleItem = {
  id: string;
  number: number;
  name: string;
  styleLabel: string;
  tagline: string;
  image: string;
  startingPrice: string;
  priceSub: string;
  category: Exclude<ShirtCategory, "all">;
  badge?: string;
  personalizable: string;
};

const GRAD_SHIRT_STYLES: GradShirtStyleItem[] = [
  {
    id: "grad_shirt_1_the_legacy",
    number: 1,
    name: "The Legacy",
    styleLabel: "Vintage '90s Bootleg Collage",
    tagline: "Oversized concert-tee aesthetic with multiple graduate portraits, lightning effects & bold SENIOR 2027 type.",
    image: "/images/graduation/shirts/grad-shirt-1-the-legacy.webp",
    startingPrice: "$34.99",
    priceSub: "Personalized Photo Tee",
    category: "photo-family",
    badge: "Top Pick",
    personalizable: "Graduate name, 2–4 photos, school & lightning color",
  },
  {
    id: "grad_shirt_2_the_final_lap",
    number: 2,
    name: "The Final Lap",
    styleLabel: "Motorsport & Racing",
    tagline: "Checkered flags, racing #27 badge, speed lines & vintage motorsport typography in your school colors.",
    image: "/images/graduation/shirts/grad-shirt-2-the-final-lap.webp",
    startingPrice: "$29.99",
    priceSub: "Comfort Colors / Softstyle",
    category: "aesthetic",
    badge: "Trending",
    personalizable: "School colors, year & custom race number",
  },
  {
    id: "grad_shirt_3_senior_society",
    number: 3,
    name: "Senior Society",
    styleLabel: "Luxury Streetwear",
    tagline: "Gothic typography, metallic-gold Roman numerals (MMXXVII), subtle chest print & oversized back graphic.",
    image: "/images/graduation/shirts/grad-shirt-3-senior-society.webp",
    startingPrice: "$39.99",
    priceSub: "Front + Oversized Back",
    category: "streetwear",
    badge: "Front + Back",
    personalizable: "Name, school, Roman numerals & color palette",
  },
  {
    id: "grad_shirt_4_the_senior_era",
    number: 4,
    name: "The Senior Era",
    styleLabel: "Coquette & Preppy",
    tagline: "Checkered coquette bow, pastel ribbons, collegiate block lettering & 'In My Senior Era' script.",
    image: "/images/graduation/shirts/grad-shirt-4-the-senior-era.webp",
    startingPrice: "$29.99",
    priceSub: "Softstyle / Comfort Colors",
    category: "aesthetic",
    badge: "Trending",
    personalizable: "Graduate name, bow accent & pastel/school colors",
  },
  {
    id: "grad_shirt_5_varsity_27",
    number: 5,
    name: "Varsity '27",
    styleLabel: "Faux Chenille & Patchwork",
    tagline: "Ultra HD DTF printed artwork simulating stitched varsity chenille patches & collegiate textures—zero bulk.",
    image: "/images/graduation/shirts/grad-shirt-5-varsity-27.webp",
    startingPrice: "$29.99",
    priceSub: "Tee, Crewneck or Hoodie",
    category: "aesthetic",
    personalizable: "School colors, school name & graduation year",
  },
  {
    id: "grad_shirt_6_the_final_tour",
    number: 6,
    name: "The Final Tour",
    styleLabel: "Senior World Tour Merch",
    tagline: "Concert-merch style front chest emblem & oversized back tour dates showcasing milestones or classmates.",
    image: "/images/graduation/shirts/grad-shirt-6-the-final-tour.webp",
    startingPrice: "$39.99",
    priceSub: "Front + Oversized Back",
    category: "streetwear",
    badge: "Front + Back",
    personalizable: "Name, school, milestone dates or senior roster",
  },
  {
    id: "grad_shirt_7_graduation_headlines",
    number: 7,
    name: "Graduation Headlines",
    styleLabel: "Newspaper & Magazine Cover",
    tagline: "Editorial front-page layout starring the graduate's portrait, custom headlines, honors & ceremony date.",
    image: "/images/graduation/shirts/grad-shirt-7-graduation-headlines.webp",
    startingPrice: "$34.99",
    priceSub: "Custom Editorial Print",
    category: "photo-family",
    personalizable: "Portrait photo, headline, honors & grad date",
  },
  {
    id: "grad_shirt_8_the_grad_entourage",
    number: 8,
    name: "The Grad Entourage",
    styleLabel: "Matching Family Squad",
    tagline: "Coordinated shirts for Mom, Dad, Siblings, Grandparents & Crew featuring the graduate's photo & name.",
    image: "/images/graduation/shirts/grad-shirt-8-the-grad-entourage.webp",
    startingPrice: "$109.99",
    priceSub: "5-Shirt Family Bundle",
    category: "photo-family",
    badge: "Bundle Deal",
    personalizable: "Graduate photo, name, colors & each family role",
  },
];

const TRENDING_PALETTES = [
  { name: "Vintage Streetwear", colors: ["#242424", "#E9DDC6", "#8C3139", "#777974"], label: "Charcoal, Cream, Burgundy & Ash" },
  { name: "Coquette & Preppy", colors: ["#E9AAC0", "#FAEADA", "#ABC4DE", "#A96E87"], label: "Pastel Pink, Blush Cream & Baby Blue" },
  { name: "Luxury Graduate", colors: ["#161616", "#C5A45D", "#F1E9DA", "#FFFFFF"], label: "Jet Black, Metallic Gold & Champagne" },
  { name: "Retro Sportswear", colors: ["#74252F", "#183B35", "#D5AB62", "#E4DCC7"], label: "Crimson, Forest Green, Gold & Oatmeal" },
  { name: "Y2K Futuristic", colors: ["#151515", "#C0C5CD", "#8359DB", "#3CA8D4"], label: "Black, Chrome Silver, Purple & Cyan" },
];

const GRAD_PRICING_TIERS = [
  { label: "Gildan 64000 Softstyle Tee", price: "$24.99", note: "Standard Grad Tee" },
  { label: "Comfort Colors 1717 Tee", price: "$29.99", note: "Vintage Washed Pepper / Ivory / Bay" },
  { label: "Photo Collage / Editorial Tee", price: "$34.99", note: "Custom Multi-Photo Print" },
  { label: "Front + Oversized Back Tee", price: "$39.99", note: "Streetwear & Tour Edition" },
  { label: "Gildan 18000 Crewneck", price: "$39.99", note: "Classic Collegiate Fleece" },
  { label: "Gildan 18500 Grad Hoodie", price: "$49.99", note: "Heavyweight Keepsake Hoodie" },
  { label: "5-Shirt Grad Family Bundle", price: "$109.99", note: "Save on Matching Squad Tees!", highlight: true },
];

type StoleStyleItem = {
  id: string;
  number: number;
  name: string;
  tagline: string;
  image: string;
  technique: "All-Over Sublimation" | "DTF or Sublimation";
  startingPrice: string;
  bulkPrice: string;
  category: Exclude<StoleCategory, "all">;
  badge?: string;
  intakeHint: string;
};

const STOLE_STYLES: StoleStyleItem[] = [
  {
    id: "style_7_electric_collage",
    number: 7,
    name: "Electric Photo Collage",
    tagline: "90s bootleg lightning nebula, 3D chrome vertical name & seamlessly blended portrait cutouts.",
    image: "/images/graduation/style-7-electric-collage.webp",
    technique: "All-Over Sublimation",
    startingPrice: "$39",
    bulkPrice: "$28+ (12+)",
    category: "photo",
    badge: "Viral Bestseller",
    intakeHint: "Send 3–4 photos, First Name, School Name, Class Year & Lightning Color",
  },
  {
    id: "style_8_brushstroke_spirit",
    number: 8,
    name: "Brushstroke Spirit & Quote",
    tagline: "Two-tone diagonal paint-brush school colors, quote, org/school stack & tip portraits.",
    image: "/images/graduation/style-8-brushstroke-spirit.webp",
    technique: "All-Over Sublimation",
    startingPrice: "$39",
    bulkPrice: "$28+ (12+)",
    category: "photo",
    badge: "Most Popular",
    intakeHint: "Send 2 school colors, 2 grad photos, Name, School/Org, Quote & Class Year",
  },
  {
    id: "style_9_athlete_splatter",
    number: 9,
    name: "Athlete & Mascot Splatter",
    tagline: "Grunge school splatter combining cap-and-gown portrait, full-body sports action & mascot.",
    image: "/images/graduation/style-9-athlete-splatter.webp",
    technique: "All-Over Sublimation",
    startingPrice: "$39",
    bulkPrice: "$28+ (12+)",
    category: "photo",
    badge: "Senior Athletes",
    intakeHint: "Send cap-and-gown photo, sports action photo, mascot/logo, School & Colors",
  },
  {
    id: "style_2_photo_tribute",
    number: 2,
    name: "The Photo Tribute",
    tagline: "Smooth color gradient & gold bokeh with 2–4 gold-framed senior or family portraits.",
    image: "/images/graduation/style-2-photo-tribute.webp",
    technique: "All-Over Sublimation",
    startingPrice: "$39",
    bulkPrice: "$28+ (12+)",
    category: "photo",
    intakeHint: "Send 2–4 photos, Name, Class Year, School Colors & optional short quote",
  },
  {
    id: "style_3_heritage_pride",
    number: 3,
    name: "Heritage & Pride",
    tagline: "Vibrant Kente or country flag flowing down one panel paired with sleek crest & lettering.",
    image: "/images/graduation/style-3-heritage-pride.webp",
    technique: "All-Over Sublimation",
    startingPrice: "$39",
    bulkPrice: "$28+ (12+)",
    category: "heritage",
    badge: "Cultural Favorite",
    intakeHint: "Choose Kente or 1–2 country flags, Name, School Logo & Class Year",
  },
  {
    id: "style_5_luxe_gold_glam",
    number: 5,
    name: "Luxe Gold & Glam",
    tagline: "Dark marble veining, faux-gold shimmer borders, script name, degree/major & oval portrait.",
    image: "/images/graduation/style-5-luxe-gold-glam.webp",
    technique: "All-Over Sublimation",
    startingPrice: "$39",
    bulkPrice: "$28+ (12+)",
    category: "heritage",
    badge: "College & Nursing",
    intakeHint: "Pick base color, Name, Degree/Major (B.S.N., M.B.A., etc.) & optional portrait",
  },
  {
    id: "style_1_classic_scholar",
    number: 1,
    name: "The Classic Scholar",
    tagline: "Timeless solid satin with metallic-gold border, school crest, vertical school name & year.",
    image: "/images/graduation/style-1-classic-scholar.webp",
    technique: "DTF or Sublimation",
    startingPrice: "$29",
    bulkPrice: "$22+ (12+)",
    category: "classic",
    intakeHint: "Pick stole color(s), School/Major text, Graduate Name & optional crest",
  },
  {
    id: "style_4_bold_varsity",
    number: 4,
    name: "The Bold Varsity",
    tagline: "Collegiate diagonal stripes, bold athletic block lettering, mascot emblem & jersey number.",
    image: "/images/graduation/style-4-bold-varsity.webp",
    technique: "DTF or Sublimation",
    startingPrice: "$32",
    bulkPrice: "$24+ (12+)",
    category: "classic",
    intakeHint: "Send primary/secondary colors, School/Team, Name, Jersey # & mascot",
  },
  {
    id: "style_6_group_org",
    number: 6,
    name: "The Group / Organization",
    tagline: "Unified honor society, club, or cohort sash with emblem, Est. year & optional member names.",
    image: "/images/graduation/style-6-group-org.webp",
    technique: "DTF or Sublimation",
    startingPrice: "$29",
    bulkPrice: "$20+ (24+)",
    category: "classic",
    badge: "Best for Bulk",
    intakeHint: "Send org colors, emblem/crest, org letters/title & member name list",
  },
];

const GRAD_APPAREL_HIGHLIGHTS = [
  {
    id: "gildan-64000",
    title: "Custom Graduation Tees",
    subtitle: "Proud Mom, Dad, Squad & Class of 2027",
    image: "/images/apparel/gildan-64000.jpg",
    priceNote: "Full-color Ultra HD DTF • Youth XS–Adult 5XL",
    description:
      "Soft ringspun tees for the entire grad crew—upload a senior photo collage or matching family design with optional individual names on the back.",
  },
  {
    id: "gildan-18500",
    title: "Senior Class & College Hoodies",
    subtitle: "Heavyweight Keepsake Hoodies",
    image: "/images/apparel/gildan-18500.jpg",
    priceNote: "Plush 8 oz fleece • Front, Back & Sleeve Prints",
    description:
      "Cozy heavy-blend hoodies customized with school colors, senior rosters, graduation years, or matching club and fraternity/sorority crests.",
  },
  {
    id: "gildan-18000",
    title: "Grad Party Crewneck Sweatshirts",
    subtitle: "Classic Collegiate Crewnecks",
    image: "/images/apparel/gildan-18000.jpg",
    priceNote: "Vibrant commercial DTF • Zero hidden fees",
    description:
      "Timeless university-style crewnecks for grad night, college send-offs, and family celebration weekends—available in 30+ colors.",
  },
];

const GRAD_FAQS = [
  {
    q: "Do I need to remove the background from my photos before uploading?",
    a: "Nope! Just upload your regular phone or senior portrait photos. Our design team automatically removes backgrounds and smoothly blends your portraits into the stole layout—then sends you a free digital mockup proof to approve before anything goes to press.",
  },
  {
    q: "What is the difference between Sublimation and Commercial Ultra HD DTF stoles & sashes?",
    a: "All-Over Sublimation dyes edge-to-edge full-color artwork (photos, lightning, marble, Kente, flags, brushstrokes) directly into glossy white 70\" satin with zero hand feel. Commercial Ultra HD DTF is ideal for solid colored satin graduation sashes and stoles with crisp crests, text, and logos—and is also what we use on all custom graduation tees, hoodies, and sweatshirts.",
  },
  {
    q: "Is there a minimum order for custom graduation stoles, sashes, or family shirts?",
    a: "No minimums! You can order a single custom graduation sash or stole for one graduate or 200+ for an entire senior class, honor society, or university department—with automatic bulk price breaks starting at 12+ pieces.",
  },
  {
    q: "How fast is turnaround before graduation day?",
    a: "Standard turnaround is 7–10 business days (often sooner!) after you approve your digital mockup proof. Need a rush order for an upcoming ceremony? Note your graduation date in the form below and Dash's crew will prioritize your timeline.",
  },
];

export const Route = createFileRoute("/services/graduation")({
  head: () => ({
    meta: [
      { title: "Custom Graduation Stoles, Sashes, Tees & Hoodies | Fast Apparel" },
      {
        name: "description",
        content:
          "Design custom 70-inch graduation stoles and sashes (all-over sublimation photo sashes & commercial Ultra HD DTF) plus matching Class of 2027 family tees, senior hoodies, and crewnecks. Free digital proof & fast turnaround.",
      },
    ],
  }),
  component: GraduationPage,
});

function GraduationPage() {
  const [categoryFilter, setCategoryFilter] = useState<StoleCategory>("all");
  const [shirtFilter, setShirtFilter] = useState<ShirtCategory>("all");
  const [selectedStyleId, setSelectedStyleId] = useState<string>(STOLE_STYLES[0].id);
  const [selectedShirtStyleId, setSelectedShirtStyleId] = useState<string>(GRAD_SHIRT_STYLES[0].id);
  const [selectedBlank, setSelectedBlank] = useState<string>("Comfort Colors 1717 Vintage Tee ($29.99+)");
  const [orderPackage, setOrderPackage] = useState<"stoles" | "apparel" | "bundle">("bundle");
  const [stoleTechnique, setStoleTechnique] = useState<string>("All-Over Sublimation (Full Color)");
  const [stoleQty, setStoleQty] = useState<string>("1");
  const [graduateName, setGraduateName] = useState<string>("");
  const [schoolName, setSchoolName] = useState<string>("");
  const [classYear, setClassYear] = useState<string>("2027");
  const [colors, setColors] = useState<string>("");
  const [extraText, setExtraText] = useState<string>("");
  const [apparelTypes, setApparelTypes] = useState<string[]>(["Custom Grad Tees"]);
  const [apparelQtyNotes, setApparelQtyNotes] = useState<string>("");
  const [customerName, setCustomerName] = useState<string>("");
  const [customerEmail, setCustomerEmail] = useState<string>("");
  const [customerPhone, setCustomerPhone] = useState<string>("");
  const [gradDate, setGradDate] = useState<string>("");
  const [zipCode, setZipCode] = useState<string>("");
  const [uploadedFiles, setUploadedFiles] = useState<File[]>([]);
  const [captchaToken, setCaptchaToken] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [submitted, setSubmitted] = useState(false);
  const [openFaq, setOpenFaq] = useState<number | null>(0);
  const [calcStyleId, setCalcStyleId] = useState<string>("gildan-64000");
  const [lightboxItem, setLightboxItem] = useState<{
    kind: "stole" | "shirt";
    title: string;
    subtitle: string;
    price: string;
    image: string;
    details: string;
    stole?: StoleStyleItem;
    shirt?: GradShirtStyleItem;
  } | null>(null);

  useEffect(() => {
    if (!lightboxItem) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") setLightboxItem(null);
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [lightboxItem]);

  const formRef = useRef<HTMLDivElement>(null);
  const submitQuote = useServerFn(submitQuoteRequest);

  const selectedStyle = STOLE_STYLES.find((s) => s.id === selectedStyleId) || STOLE_STYLES[0];
  const selectedShirtStyle =
    GRAD_SHIRT_STYLES.find((s) => s.id === selectedShirtStyleId) || GRAD_SHIRT_STYLES[0];
  const calcApparel = APPAREL_STYLES.find((a) => a.id === calcStyleId) || APPAREL_STYLES[0];

  const visibleStyles =
    categoryFilter === "all"
      ? STOLE_STYLES
      : STOLE_STYLES.filter((s) => s.category === categoryFilter);

  const visibleShirtStyles =
    shirtFilter === "all"
      ? GRAD_SHIRT_STYLES
      : GRAD_SHIRT_STYLES.filter((s) => s.category === shirtFilter);

  const handleSelectShirtStyle = (shirt: GradShirtStyleItem) => {
    setSelectedShirtStyleId(shirt.id);
    if (orderPackage === "stoles") {
      setOrderPackage("bundle");
    }
    if (shirt.id === "grad_shirt_8_the_grad_entourage") {
      setSelectedBlank("5-Shirt Graduation Family Bundle ($109.99)");
    } else if (shirt.priceSub.includes("Front + Oversized Back")) {
      setSelectedBlank("Front + Oversized Back Streetwear Tee ($39.99)");
    } else if (shirt.id === "grad_shirt_1_the_legacy" || shirt.id === "grad_shirt_7_graduation_headlines") {
      setSelectedBlank("Personalized Photo Collage / Editorial Tee ($34.99)");
    } else {
      setSelectedBlank("Comfort Colors 1717 Vintage Tee ($29.99)");
    }
    formRef.current?.scrollIntoView({ behavior: "smooth", block: "start" });
  };

  const handleSelectStyle = (style: StoleStyleItem) => {
    setSelectedStyleId(style.id);
    if (style.technique === "All-Over Sublimation") {
      setStoleTechnique("All-Over Sublimation (Full Color)");
    } else {
      setStoleTechnique("Classic Colored Satin (Commercial DTF)");
    }
    if (orderPackage === "apparel") {
      setOrderPackage("bundle");
    }
    formRef.current?.scrollIntoView({ behavior: "smooth", block: "start" });
  };

  const toggleApparelType = (label: string) => {
    setApparelTypes((prev) =>
      prev.includes(label) ? prev.filter((item) => item !== label) : [...prev, label]
    );
  };

  const handleFilePick = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = Array.from(e.target.files || []);
    if (!files.length) return;
    setUploadedFiles((prev) => [...prev, ...files].slice(0, 12));
    e.target.value = "";
  };

  const removeFile = (index: number) => {
    setUploadedFiles((prev) => prev.filter((_, i) => i !== index));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!customerName.trim() || !customerEmail.trim()) {
      toast.error("Please enter your name and email so we can send your free mockup proof.");
      return;
    }
    if (!captchaToken) {
      toast.error("Please complete the verification checkbox before submitting.");
      return;
    }

    setSubmitting(true);
    try {
      const uploadedUrls: string[] = [];
      for (const file of uploadedFiles) {
        const cleanName = file.name.replace(/[^a-zA-Z0-9._-]/g, "_");
        const path = `graduation/${Date.now()}_${Math.random().toString(36).slice(2, 8)}_${cleanName}`;
        const { error: uploadError } = await supabase.storage
          .from("quote_artwork")
          .upload(path, file, { contentType: file.type || "application/octet-stream" });
        if (uploadError) {
          throw new Error(`Could not upload ${file.name}: ${uploadError.message}`);
        }
        const { data: pub } = supabase.storage.from("quote_artwork").getPublicUrl(path);
        if (pub?.publicUrl) {
          uploadedUrls.push(pub.publicUrl);
        }
      }

      const detailLines = [
        `=== GRADUATION ORDER REQUEST ===`,
        `Package: ${
          orderPackage === "bundle"
            ? "Graduation Stole(s) + Custom Grad Apparel Bundle"
            : orderPackage === "stoles"
              ? "Custom Graduation Stole(s)"
              : "Custom Graduation Tees / Hoodies / Sweatshirts"
        }`,
      ];

      if (orderPackage !== "apparel") {
        detailLines.push(
          `Stole Style: #${selectedStyle.number} — ${selectedStyle.name} (${selectedStyle.id})`,
          `Stole Print Technique: ${stoleTechnique}`,
          `Stole Quantity: ${stoleQty}`,
          `Graduate Name: ${graduateName || "TBD"}`,
          `School / University: ${schoolName || "TBD"}`,
          `Class Year: ${classYear || "2027"}`,
          `Colors / Glow Color: ${colors || "TBD"}`,
          `Quote / Degree / Org / Jersey #: ${extraText || "None specified"}`
        );
      }

      if (orderPackage !== "stoles") {
        detailLines.push(
          `--- THE GRAD COLLECTION '27 Apparel ---`,
          `Selected Shirt Design: #${selectedShirtStyle.number} — ${selectedShirtStyle.name} (${selectedShirtStyle.styleLabel})`,
          `Preferred Blank / Bundle: ${selectedBlank}`,
          `Garments Selected: ${apparelTypes.length ? apparelTypes.join(", ") : "TBD"}`,
          `Apparel Sizes & Notes: ${apparelQtyNotes || "TBD"}`
        );
      }

      await submitQuote({
        data: {
          service:
            orderPackage === "stoles"
              ? "Graduation Stoles & Sashes"
              : orderPackage === "bundle"
                ? "Graduation Stoles, Sashes & Apparel Bundle"
                : "Graduation Tees, Hoodies & Sweatshirts",
          quantity: stoleQty,
          turnaround: gradDate ? "rush" : "standard",
          turnaroundEstimate: "7–10 business days (often sooner)",
          deadline: gradDate || undefined,
          zipCode: zipCode || undefined,
          details: detailLines.join("\n"),
          fileNames: uploadedUrls,
          name: customerName.trim(),
          company: schoolName.trim() || undefined,
          email: customerEmail.trim(),
          phone: customerPhone.trim() || undefined,
          captchaToken,
          productId: selectedStyle.id,
        },
      });

      setSubmitted(true);
      toast.success("Request received! We'll send your custom digital proof & quote within 24 hours.");
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : "Something went wrong submitting your request.";
      toast.error(msg);
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <SiteLayout>
      {/* HERO SECTION */}
      <section className="bg-hero border-b overflow-hidden">
        <div className="mx-auto max-w-7xl px-4 py-14 md:py-20 grid lg:grid-cols-12 gap-10 items-center">
          <div className="lg:col-span-6">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-magenta-brand/10 border border-magenta-brand/30 text-magenta-brand text-xs font-extrabold uppercase tracking-[0.16em] mb-4">
              <GraduationCap className="w-4 h-4" /> Class of 2027 • Custom Graduation Headquarters
            </div>
            <h1 className="font-display text-4xl md:text-5xl lg:text-6xl leading-[1.06] text-ink">
              Custom Graduation Stoles, Sashes, Tees &amp; Hoodies Made to Stand Out.
            </h1>
            <p className="mt-5 text-lg text-muted-foreground leading-relaxed max-w-xl">
              Walk across the stage in a <strong>custom 70&quot; glossy satin graduation stole or sash</strong>—designed
              from your photos, school colors, flags, and logos—and outfit the whole family in matching{" "}
              <strong>Class of 2027 tees, hoodies, and crewnecks</strong>.
            </p>

            <div className="mt-7 flex flex-wrap gap-3">
              <Button
                size="lg"
                className="shadow-pop border-2 border-ink text-base h-14 px-7 font-bold"
                onClick={() =>
                  document.getElementById("stole-styles")?.scrollIntoView({ behavior: "smooth" })
                }
              >
                <Sparkles className="w-4 h-4 mr-2" /> Pick Your Stole / Sash Style
              </Button>
              <Button
                size="lg"
                variant="outline"
                className="border-2 border-ink text-ink font-bold h-14 px-6 hover:bg-ink hover:text-white"
                onClick={() =>
                  document.getElementById("grad-apparel")?.scrollIntoView({ behavior: "smooth" })
                }
              >
                <Shirt className="w-4 h-4 mr-2" /> Grad Tees &amp; Hoodies
              </Button>
            </div>

            <div className="mt-7 grid grid-cols-2 sm:grid-cols-3 gap-3 text-xs sm:text-sm font-semibold text-foreground/85">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-green-600 shrink-0" /> No Minimums (1 to 500+)
              </div>
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-green-600 shrink-0" /> Free Photo BG Removal
              </div>
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-green-600 shrink-0" /> Free Digital Proof
              </div>
            </div>

            <div className="mt-6 inline-flex items-center gap-3 bg-white/90 border-2 border-ink/15 rounded-2xl px-4 py-2.5 shadow-sm">
              <img
                src="/images/mascot/dash_avatar_circle.webp"
                alt="Dash the Cheetah"
                className="w-10 h-10 rounded-full border-2 border-cyan-brand shrink-0"
              />
              <div className="text-xs leading-snug">
                <span className="font-extrabold text-ink block">
                  Dash&apos;s Graduation Speed Guarantee
                </span>
                <span className="text-muted-foreground">
                  Send your photos &amp; text → approve your digital proof in 24 hrs → fast 7–10 day turnaround!
                </span>
              </div>
            </div>
          </div>

          {/* 3-Stole Visual Showcase Grid */}
          <div className="lg:col-span-6 relative">
            <div className="grid grid-cols-2 gap-4">
              <div className="col-span-2 sm:col-span-1 bg-white rounded-2xl border-2 border-ink shadow-pop p-3 relative group">
                <span className="absolute top-3 left-3 z-10 bg-magenta-brand text-white text-[10px] font-black uppercase tracking-wider px-2.5 py-1 rounded-full">
                  #1 Viral Style
                </span>
                <img
                  src="/images/graduation/style-7-electric-collage.webp"
                  alt="Electric Photo Collage Custom Graduation Stole"
                  className="w-full aspect-square object-contain rounded-xl transition-transform duration-300 group-hover:scale-105"
                />
                <div className="mt-2 flex items-center justify-between text-xs font-bold px-1">
                  <span>Electric Photo Collage</span>
                  <span className="text-magenta-brand">From $39</span>
                </div>
              </div>

              <div className="col-span-2 sm:col-span-1 grid grid-cols-2 sm:grid-cols-1 gap-4">
                <div className="bg-white rounded-2xl border-2 border-ink shadow-sm p-2.5 relative group">
                  <img
                    src="/images/graduation/style-3-heritage-pride.webp"
                    alt="Heritage and Kente Custom Graduation Stole"
                    className="w-full aspect-square sm:aspect-[16/10] object-contain rounded-lg transition-transform duration-300 group-hover:scale-105"
                  />
                  <div className="mt-1.5 flex items-center justify-between text-xs font-bold px-1">
                    <span>Heritage &amp; Pride</span>
                    <span className="text-magenta-brand">$39</span>
                  </div>
                </div>
                <div className="bg-white rounded-2xl border-2 border-ink shadow-sm p-2.5 relative group">
                  <img
                    src="/images/graduation/style-5-luxe-gold-glam.webp"
                    alt="Luxe Gold and Glam Custom Graduation Stole"
                    className="w-full aspect-square sm:aspect-[16/10] object-contain rounded-lg transition-transform duration-300 group-hover:scale-105"
                  />
                  <div className="mt-1.5 flex items-center justify-between text-xs font-bold px-1">
                    <span>Luxe Gold &amp; Glam</span>
                    <span className="text-magenta-brand">$39</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* 9-STYLE STOLE GALLERY */}
      <section id="stole-styles" className="py-16 md:py-20 bg-background">
        <div className="mx-auto max-w-7xl px-4">
          <div className="text-center max-w-3xl mx-auto">
            <p className="text-xs font-extrabold uppercase tracking-[0.2em] text-magenta-brand mb-2">
              Step 1 • Pick Your Starting Style
            </p>
            <h2 className="font-display text-3xl md:text-5xl text-ink">
              9 Custom Graduation Stole &amp; Sash Styles
            </h2>
            <p className="mt-3 text-muted-foreground text-base md:text-lg">
              Every graduation stole &amp; sash is crafted on a <strong>70&quot; glossy polyester satin V-neck blank</strong>{" "}
              with pointed arrow tips. Pick a style below, send us your photos, school colors, and text—we customize
              every detail for you.
            </p>

            {/* Filter Pills */}
            <div className="mt-6 flex flex-wrap justify-center gap-2">
              {[
                { key: "all" as const, label: "All 9 Styles" },
                { key: "photo" as const, label: "Photo Collages" },
                { key: "heritage" as const, label: "Heritage & Luxe" },
                { key: "classic" as const, label: "Classic, Varsity & Bulk" },
              ].map((tab) => (
                <button
                  key={tab.key}
                  type="button"
                  onClick={() => setCategoryFilter(tab.key)}
                  className={`px-4 py-2 rounded-full text-xs sm:text-sm font-bold border-2 transition-all ${
                    categoryFilter === tab.key
                      ? "bg-ink text-white border-ink shadow-sm"
                      : "bg-white text-ink border-ink/20 hover:border-ink"
                  }`}
                >
                  {tab.label}
                </button>
              ))}
            </div>
          </div>

          <div className="mt-10 grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
            {visibleStyles.map((style) => {
              const isSelected = selectedStyleId === style.id;
              return (
                <div
                  key={style.id}
                  className={`bg-white rounded-2xl border-2 transition-all flex flex-col overflow-hidden ${
                    isSelected
                      ? "border-magenta-brand ring-4 ring-magenta-brand/15 shadow-lg"
                      : "border-ink/15 hover:border-ink shadow-sm hover:shadow-md"
                  }`}
                >
                  <div
                    role="button"
                    tabIndex={0}
                    onClick={() =>
                      setLightboxItem({
                        kind: "stole",
                        title: `Style #${style.number}: ${style.name}`,
                        subtitle: style.technique,
                        price: `${style.startingPrice} (Bulk ${style.bulkPrice})`,
                        image: style.image,
                        details: `${style.tagline} — ${style.intakeHint}`,
                        stole: style,
                      })
                    }
                    onKeyDown={(e) => {
                      if (e.key === "Enter" || e.key === " ") {
                        e.preventDefault();
                        setLightboxItem({
                          kind: "stole",
                          title: `Style #${style.number}: ${style.name}`,
                          subtitle: style.technique,
                          price: `${style.startingPrice} (Bulk ${style.bulkPrice})`,
                          image: style.image,
                          details: `${style.tagline} — ${style.intakeHint}`,
                          stole: style,
                        });
                      }
                    }}
                    className="relative bg-white p-4 border-b border-border/60 cursor-zoom-in group"
                  >
                    <div className="absolute top-3 left-3 z-10 flex flex-wrap gap-1.5">
                      <span className="bg-ink text-white text-[10px] font-black uppercase tracking-wider px-2.5 py-1 rounded-full">
                        Style #{style.number}
                      </span>
                      {style.badge && (
                        <span className="bg-yellow-brand text-ink text-[10px] font-black uppercase tracking-wider px-2.5 py-1 rounded-full border border-ink">
                          {style.badge}
                        </span>
                      )}
                    </div>
                    <span className="absolute bottom-3 right-3 z-10 inline-flex items-center gap-1 bg-ink/80 text-white text-[10px] font-bold px-2.5 py-1 rounded-full backdrop-blur-xs group-hover:bg-magenta-brand transition-colors">
                      <ZoomIn className="w-3 h-3" /> Tap to Zoom
                    </span>
                    <img
                      src={style.image}
                      alt={`${style.name} Custom Graduation Stole`}
                      className="w-full aspect-square object-contain transition-transform duration-300 group-hover:scale-105"
                      loading="lazy"
                    />
                  </div>

                  <div className="p-5 flex-1 flex flex-col">
                    <div className="flex items-start justify-between gap-2">
                      <h3 className="font-display text-xl text-ink leading-tight">{style.name}</h3>
                      <div className="text-right shrink-0">
                        <span className="text-lg font-black text-magenta-brand block leading-none">
                          {style.startingPrice}
                        </span>
                        <span className="text-[11px] text-muted-foreground font-semibold">
                          Bulk {style.bulkPrice}
                        </span>
                      </div>
                    </div>

                    <div className="mt-2">
                      <span className="inline-flex items-center gap-1 text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-cyan-brand/15 text-ink">
                        <Layers className="w-3 h-3 text-cyan-brand" /> {style.technique}
                      </span>
                    </div>

                    <p className="mt-3 text-sm text-muted-foreground leading-relaxed flex-1">
                      {style.tagline}
                    </p>

                    <p className="mt-3 text-xs text-ink/75 bg-muted/60 rounded-lg px-3 py-2 border border-border">
                      <strong>What to send:</strong> {style.intakeHint}
                    </p>

                    <Button
                      type="button"
                      onClick={() => handleSelectStyle(style)}
                      className={`mt-4 w-full font-bold border-2 border-ink ${
                        isSelected
                          ? "bg-magenta-brand hover:bg-magenta-brand/90 text-white"
                          : "bg-yellow-brand hover:bg-yellow-brand/90 text-ink shadow-pop"
                      }`}
                    >
                      {isSelected ? "Selected — Customize Below ↓" : `Customize Style #${style.number}`}
                    </Button>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      </section>

      {/* SUBLIMATION VS ULTRA HD DTF EXPLAINER */}
      <section className="py-16 bg-ink text-background">
        <div className="mx-auto max-w-7xl px-4">
          <div className="text-center max-w-3xl mx-auto mb-12">
            <p className="text-xs font-extrabold uppercase tracking-[0.2em] text-yellow-brand mb-2">
              Two Pro Print Finishes • Zero Hidden Fees
            </p>
            <h2 className="font-display text-3xl md:text-4xl">
              How We Print Your Graduation Stole or Sash
            </h2>
            <p className="mt-3 text-background/75">
              Not sure which technique fits your vision? Just pick your style and send your photos—we automatically
              match your design to the best print method.
            </p>
          </div>

          <div className="grid md:grid-cols-2 gap-6 max-w-5xl mx-auto">
            <div className="bg-white/5 border border-white/15 rounded-2xl p-7">
              <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-magenta-brand/20 text-magenta-brand text-xs font-extrabold uppercase tracking-wider mb-4">
                <Sparkles className="w-3.5 h-3.5" /> Full-Color All-Over Sublimation
              </div>
              <h3 className="font-display text-2xl text-white">Edge-to-Edge Zero-Feel Satin</h3>
              <p className="mt-2 text-sm text-background/75 leading-relaxed">
                Ink bonds directly into our glossy 100% polyester bridal satin—never cracks, never peels, and keeps
                the silky, natural drape of a graduation sash.
              </p>
              <ul className="mt-4 space-y-2 text-sm text-background/85">
                <li className="flex items-center gap-2">
                  <CheckCircle2 className="w-4 h-4 text-yellow-brand shrink-0" /> Best for photo collages, lightning, marble, Kente &amp; flags
                </li>
                <li className="flex items-center gap-2">
                  <CheckCircle2 className="w-4 h-4 text-yellow-brand shrink-0" /> Unlimited colors, gradients &amp; blended portraits
                </li>
                <li className="flex items-center gap-2">
                  <CheckCircle2 className="w-4 h-4 text-yellow-brand shrink-0" /> Starting at <strong>$39 single</strong> · <strong>$28+ bulk (12+)</strong>
                </li>
              </ul>
            </div>

            <div className="bg-white/5 border border-white/15 rounded-2xl p-7">
              <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-cyan-brand/20 text-cyan-brand text-xs font-extrabold uppercase tracking-wider mb-4">
                <Award className="w-3.5 h-3.5" /> Commercial Ultra HD DTF
              </div>
              <h3 className="font-display text-2xl text-white">Crisp Crests &amp; Colored Satin</h3>
              <p className="mt-2 text-sm text-background/75 leading-relaxed">
                Razor-sharp commercial Direct-to-Film transfers heat-pressed onto rich solid-color satin stoles (black,
                navy, maroon, emerald, royal, gold &amp; more)—and all matching graduation apparel.
              </p>
              <ul className="mt-4 space-y-2 text-sm text-background/85">
                <li className="flex items-center gap-2">
                  <CheckCircle2 className="w-4 h-4 text-cyan-brand shrink-0" /> Best for solid colored stoles, school seals, crests &amp; Greek letters
                </li>
                <li className="flex items-center gap-2">
                  <CheckCircle2 className="w-4 h-4 text-cyan-brand shrink-0" /> Vivid white &amp; metallic-look inks on dark satin &amp; cotton
                </li>
                <li className="flex items-center gap-2">
                  <CheckCircle2 className="w-4 h-4 text-cyan-brand shrink-0" /> Starting at <strong>$29 single</strong> · <strong>$20+ bulk (24+)</strong>
                </li>
              </ul>
            </div>
          </div>
        </div>
      </section>

      {/* THE GRAD COLLECTION '27 — CUSTOM GRADUATION TEES, HOODIES & SWEATSHIRTS */}
      <section id="grad-apparel" className="py-16 md:py-20 bg-muted/30 border-b">
        <div className="mx-auto max-w-7xl px-4">
          <div className="text-center max-w-3xl mx-auto mb-10">
            <p className="text-xs font-extrabold uppercase tracking-[0.2em] text-magenta-brand mb-2">
              THE GRAD COLLECTION &apos;27 • Streetwear &amp; Personalized Keepsakes
            </p>
            <h2 className="font-display text-3xl md:text-5xl text-ink">
              8 Signature Graduation Shirt, Hoodie &amp; Sweatshirt Styles
            </h2>
            <p className="mt-3 text-muted-foreground text-base md:text-lg">
              Move beyond basic grad tees. Choose from 8 fashion-forward 2027 designs printed in{" "}
              <strong>Commercial Ultra HD DTF</strong> on Gildan Softstyle, vintage{" "}
              <strong>Comfort Colors 1717</strong>, crewnecks, and hoodies—or save big with our{" "}
              <strong>5-Shirt Family Squad Bundle ($109.99)</strong>.
            </p>

            {/* Shirt Style Filter Pills */}
            <div className="mt-6 flex flex-wrap justify-center gap-2">
              {[
                { key: "all" as const, label: "All 8 Shirt Styles" },
                { key: "photo-family" as const, label: "Photo Collage & Family Squad" },
                { key: "streetwear" as const, label: "Streetwear & Tour Merch" },
                { key: "aesthetic" as const, label: "Racing, Coquette & Varsity" },
              ].map((tab) => (
                <button
                  key={tab.key}
                  type="button"
                  onClick={() => setShirtFilter(tab.key)}
                  className={`px-4 py-2 rounded-full text-xs sm:text-sm font-bold border-2 transition-all ${
                    shirtFilter === tab.key
                      ? "bg-ink text-white border-ink shadow-sm"
                      : "bg-white text-ink border-ink/20 hover:border-ink"
                  }`}
                >
                  {tab.label}
                </button>
              ))}
            </div>
          </div>

          {/* 8 Signature Graduation Shirt Design Cards */}
          <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-5">
            {visibleShirtStyles.map((shirt) => {
              const isSelected = selectedShirtStyleId === shirt.id;
              return (
                <div
                  key={shirt.id}
                  className={`bg-white rounded-2xl border-2 transition-all flex flex-col overflow-hidden ${
                    isSelected
                      ? "border-magenta-brand ring-4 ring-magenta-brand/15 shadow-lg"
                      : "border-ink/15 hover:border-ink shadow-sm hover:shadow-md"
                  }`}
                >
                  <div
                    role="button"
                    tabIndex={0}
                    onClick={() =>
                      setLightboxItem({
                        kind: "shirt",
                        title: `#${shirt.number}: ${shirt.name}`,
                        subtitle: shirt.styleLabel,
                        price: `${shirt.startingPrice} · ${shirt.priceSub}`,
                        image: shirt.image,
                        details: `${shirt.tagline} Customize: ${shirt.personalizable}`,
                        shirt,
                      })
                    }
                    onKeyDown={(e) => {
                      if (e.key === "Enter" || e.key === " ") {
                        e.preventDefault();
                        setLightboxItem({
                          kind: "shirt",
                          title: `#${shirt.number}: ${shirt.name}`,
                          subtitle: shirt.styleLabel,
                          price: `${shirt.startingPrice} · ${shirt.priceSub}`,
                          image: shirt.image,
                          details: `${shirt.tagline} Customize: ${shirt.personalizable}`,
                          shirt,
                        });
                      }
                    }}
                    className="relative bg-[#F7F7F8] p-3 border-b border-border/60 cursor-zoom-in group"
                  >
                    <div className="absolute top-2.5 left-2.5 z-10 flex flex-wrap gap-1">
                      <span className="bg-ink text-white text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-full">
                        #{shirt.number}
                      </span>
                      {shirt.badge && (
                        <span className="bg-yellow-brand text-ink text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-full border border-ink">
                          {shirt.badge}
                        </span>
                      )}
                    </div>
                    <span className="absolute bottom-2.5 right-2.5 z-10 inline-flex items-center gap-1 bg-ink/80 text-white text-[10px] font-bold px-2.5 py-1 rounded-full backdrop-blur-xs group-hover:bg-magenta-brand transition-colors">
                      <ZoomIn className="w-3 h-3" /> Zoom
                    </span>
                    <img
                      src={shirt.image}
                      alt={`${shirt.name} — ${shirt.styleLabel} Graduation Shirt`}
                      className="w-full aspect-square object-contain rounded-xl transition-transform duration-300 group-hover:scale-105"
                      loading="lazy"
                    />
                  </div>

                  <div className="p-4 flex-1 flex flex-col">
                    <div className="flex items-start justify-between gap-2">
                      <div>
                        <span className="text-[10px] font-extrabold uppercase tracking-wider text-magenta-brand block">
                          {shirt.styleLabel}
                        </span>
                        <h3 className="font-display text-lg text-ink leading-tight mt-0.5">
                          {shirt.name}
                        </h3>
                      </div>
                      <div className="text-right shrink-0">
                        <span className="text-base font-black text-magenta-brand block leading-none">
                          {shirt.startingPrice}
                        </span>
                        <span className="text-[10px] text-muted-foreground font-semibold">
                          {shirt.priceSub}
                        </span>
                      </div>
                    </div>

                    <p className="mt-2.5 text-xs text-muted-foreground leading-relaxed flex-1">
                      {shirt.tagline}
                    </p>

                    <p className="mt-2.5 text-[11px] text-ink/80 bg-muted/60 rounded-lg px-2.5 py-1.5 border border-border">
                      <strong>Customize:</strong> {shirt.personalizable}
                    </p>

                    <Button
                      type="button"
                      size="sm"
                      onClick={() => handleSelectShirtStyle(shirt)}
                      className={`mt-3 w-full font-bold border-2 border-ink ${
                        isSelected
                          ? "bg-magenta-brand hover:bg-magenta-brand/90 text-white"
                          : "bg-yellow-brand hover:bg-yellow-brand/90 text-ink shadow-pop"
                      }`}
                    >
                      {isSelected ? "Selected — Customize Below ↓" : `Pick "${shirt.name}"`}
                    </Button>
                  </div>
                </div>
              );
            })}
          </div>

          {/* Transparent Pricing & 5-Shirt Family Bundle Strip */}
          <div className="mt-10 bg-white rounded-2xl border-2 border-ink p-6 shadow-sm">
            <div className="flex flex-wrap items-center justify-between gap-2 mb-5">
              <div>
                <h3 className="font-display text-2xl text-ink">
                  Graduation Apparel Pricing &amp; Family Bundles
                </h3>
                <p className="text-xs sm:text-sm text-muted-foreground">
                  Available on Gildan 64000, vintage Comfort Colors 1717 (Pepper, Ivory, Bay &amp; more), crewnecks &amp; hoodies. Sizes 2XL+ add $4.
                </p>
              </div>
              <span className="text-xs font-extrabold uppercase tracking-wider bg-magenta-brand/10 text-magenta-brand px-3 py-1 rounded-full">
                Zero Hidden Fees • Bulk Discounts 12+
              </span>
            </div>
            <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-7 gap-3">
              {GRAD_PRICING_TIERS.map((tier) => (
                <div
                  key={tier.label}
                  className={`rounded-xl p-3.5 border-2 flex flex-col justify-between ${
                    tier.highlight
                      ? "bg-yellow-brand/25 border-ink shadow-pop"
                      : "bg-muted/30 border-border"
                  }`}
                >
                  <div className="text-xs font-bold text-ink leading-snug">{tier.label}</div>
                  <div className="mt-2">
                    <div className="font-display text-xl text-magenta-brand leading-none">
                      {tier.price}
                    </div>
                    <div className="text-[10px] text-muted-foreground font-semibold mt-1">
                      {tier.note}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* 5 Trending 2027 Color Palettes */}
          <div className="mt-8 bg-white rounded-2xl border-2 border-ink/15 p-6 shadow-sm">
            <div className="flex flex-wrap items-center justify-between gap-2 mb-4">
              <div className="flex items-center gap-2">
                <Palette className="w-5 h-5 text-magenta-brand" />
                <h3 className="font-display text-xl text-ink">
                  Trending 2027 Graduation Color Palettes
                </h3>
              </div>
              <span className="text-xs text-muted-foreground">
                Tap any palette to auto-fill your colors in the quote form (or use your own school colors!)
              </span>
            </div>
            <div className="grid sm:grid-cols-2 lg:grid-cols-5 gap-3">
              {TRENDING_PALETTES.map((pal) => (
                <button
                  key={pal.name}
                  type="button"
                  onClick={() => {
                    setColors(`${pal.name} (${pal.label})`);
                    toast.success(`Selected "${pal.name}" palette!`);
                  }}
                  className="text-left p-3 rounded-xl border-2 border-border hover:border-ink bg-muted/20 transition-all group"
                >
                  <div className="flex items-center gap-1.5 mb-2">
                    {pal.colors.map((hex) => (
                      <span
                        key={hex}
                        className="w-6 h-6 rounded-full border border-ink/25 shadow-xs"
                        style={{ backgroundColor: hex }}
                      />
                    ))}
                  </div>
                  <div className="font-bold text-xs text-ink group-hover:text-magenta-brand">
                    {pal.name}
                  </div>
                  <div className="text-[11px] text-muted-foreground leading-snug mt-0.5">
                    {pal.label}
                  </div>
                </button>
              ))}
            </div>
          </div>

          {/* Garment Highlights Row */}
          <div className="mt-10 grid md:grid-cols-3 gap-6">
            {GRAD_APPAREL_HIGHLIGHTS.map((item) => (
              <div
                key={item.id}
                className="bg-white rounded-2xl border-2 border-ink/15 hover:border-ink transition-all shadow-sm overflow-hidden flex flex-col"
              >
                <div className="bg-white p-5 border-b border-border/60">
                  <img
                    src={item.image}
                    alt={item.title}
                    className="w-full aspect-square object-contain"
                    loading="lazy"
                  />
                </div>
                <div className="p-6 flex-1 flex flex-col">
                  <span className="text-[11px] font-extrabold uppercase tracking-wider text-magenta-brand">
                    {item.subtitle}
                  </span>
                  <h3 className="font-display text-2xl text-ink mt-1">{item.title}</h3>
                  <p className="mt-2 text-sm text-muted-foreground leading-relaxed flex-1">
                    {item.description}
                  </p>
                  <p className="mt-3 text-xs font-bold text-ink/80 bg-yellow-brand/20 rounded-lg px-3 py-2">
                    {item.priceNote}
                  </p>
                  <Button
                    type="button"
                    variant="outline"
                    className="mt-4 w-full border-2 border-ink font-bold hover:bg-ink hover:text-white"
                    onClick={() => {
                      setCalcStyleId(item.id);
                      setOrderPackage("bundle");
                      if (!apparelTypes.includes(item.title)) {
                        setApparelTypes((prev) => [...prev, item.title]);
                      }
                      formRef.current?.scrollIntoView({ behavior: "smooth" });
                    }}
                  >
                    Add to My Graduation Quote ↓
                  </Button>
                </div>
              </div>
            ))}
          </div>

          {/* Group Size Collector Banner */}
          <div className="mt-10 bg-ink text-background rounded-2xl border-2 border-ink p-6 md:p-8 flex flex-col md:flex-row items-center justify-between gap-6">
            <div className="flex items-start gap-4">
              <div className="w-12 h-12 rounded-xl bg-yellow-brand text-ink flex items-center justify-center shrink-0">
                <Smartphone className="w-6 h-6" />
              </div>
              <div>
                <span className="text-xs font-extrabold uppercase tracking-wider text-yellow-brand">
                  Free for Grad Families &amp; Senior Classes
                </span>
                <h3 className="font-display text-2xl text-white mt-0.5">
                  Need to collect 15+ family or club shirt sizes?
                </h3>
                <p className="text-sm text-background/75 mt-1 max-w-2xl">
                  We set up a private <strong>Group Size Collector Link</strong> you can text straight to your family
                  group chat or senior class—everyone picks their own garment, size, and optional back name!
                </p>
              </div>
            </div>
            <Button
              asChild
              size="lg"
              className="bg-yellow-brand hover:bg-yellow-brand/90 text-ink font-bold border-2 border-white shrink-0"
            >
              <Link to="/group/demo">Preview Group Size Tool ➔</Link>
            </Button>
          </div>

          {/* Live Apparel Pricing Calculator */}
          <div className="mt-12 bg-white rounded-2xl border-2 border-ink/15 p-6 md:p-8 shadow-sm">
            <div className="flex flex-wrap items-center justify-between gap-4 mb-6">
              <div>
                <h3 className="font-display text-2xl md:text-3xl text-ink">
                  Estimate Graduation Tees, Hoodies &amp; Crewnecks
                </h3>
                <p className="text-sm text-muted-foreground">
                  Switch garments below to see instant volume pricing—then combine with your stoles for bundle savings.
                </p>
              </div>
              <div className="flex flex-wrap gap-2">
                {[
                  { id: "gildan-64000", label: "Softstyle Tee" },
                  { id: "comfort-colors-1717", label: "Comfort Colors 1717" },
                  { id: "bella-canvas-3001", label: "Premium Tee" },
                  { id: "gildan-18500", label: "Grad Hoodie" },
                  { id: "gildan-18000", label: "Grad Crewneck" },
                ].map((opt) => (
                  <button
                    key={opt.id}
                    type="button"
                    onClick={() => setCalcStyleId(opt.id)}
                    className={`px-3.5 py-1.5 rounded-full text-xs font-bold border-2 transition-colors ${
                      calcStyleId === opt.id
                        ? "bg-ink text-white border-ink"
                        : "bg-white text-ink border-ink/20 hover:border-ink"
                    }`}
                  >
                    {opt.label}
                  </button>
                ))}
              </div>
            </div>
            <PricingCalculator
              key={calcApparel.id}
              baseCost={calcApparel.baseCost ?? 4.5}
              productId={calcApparel.id}
              allowProductSelect={false}
            />
          </div>
        </div>
      </section>

      {/* INTERACTIVE GRADUATION STOLE & APPAREL QUOTE FORM */}
      <section ref={formRef} id="graduation-quote" className="py-16 md:py-20 bg-background">
        <div className="mx-auto max-w-4xl px-4">
          <div className="text-center mb-10">
            <p className="text-xs font-extrabold uppercase tracking-[0.2em] text-magenta-brand mb-2">
              Step 2 • Send Your Photos &amp; Details
            </p>
            <h2 className="font-display text-3xl md:text-5xl text-ink">
              Start Your Custom Graduation Proof
            </h2>
            <p className="mt-3 text-muted-foreground">
              Upload your photos, school logo, and text below. We&apos;ll send back a{" "}
              <strong>free custom digital mockup proof</strong> and itemized quote within 24 hours.
            </p>
          </div>

          {submitted ? (
            <div className="bg-white rounded-3xl border-2 border-ink shadow-pop p-8 md:p-12 text-center">
              <img
                src="/images/mascot/dash_thumbs_up.webp"
                alt="Dash Thumbs Up"
                className="w-24 h-24 mx-auto object-contain mb-4"
                onError={(e) => {
                  (e.currentTarget as HTMLImageElement).src = "/images/mascot/dash_avatar_circle.webp";
                }}
              />
              <h3 className="font-display text-3xl text-ink">Graduation Request Received!</h3>
              <p className="mt-3 text-muted-foreground max-w-lg mx-auto">
                Dash and our Lawrenceville design crew have your details and uploaded files. Watch your inbox (
                <strong>{customerEmail}</strong>) for your custom digital mockup proof and quote within 24 hours.
              </p>
              <div className="mt-6 flex flex-wrap justify-center gap-3">
                <Button
                  type="button"
                  onClick={() => {
                    setSubmitted(false);
                    setUploadedFiles([]);
                    setCaptchaToken(null);
                  }}
                  variant="outline"
                  className="border-2 border-ink font-bold"
                >
                  Submit Another Stole / Order
                </Button>
                <Button asChild className="border-2 border-ink shadow-pop font-bold">
                  <Link to="/">Back to Home</Link>
                </Button>
              </div>
            </div>
          ) : (
            <form
              onSubmit={handleSubmit}
              className="bg-white rounded-3xl border-2 border-ink shadow-pop p-6 md:p-10 space-y-8"
            >
              {/* Package Type */}
              <div>
                <Label className="text-sm font-extrabold uppercase tracking-wider text-ink block mb-3">
                  1. What Are You Ordering?
                </Label>
                <div className="grid sm:grid-cols-3 gap-3">
                  {[
                    { key: "bundle" as const, title: "Stole / Sash + Grad Apparel", sub: "Best Value Bundle" },
                    { key: "stoles" as const, title: "Graduation Stole / Sash Only", sub: "1 to 500+ Stoles & Sashes" },
                    { key: "apparel" as const, title: "Grad Tees / Hoodies Only", sub: "Family & Senior Gear" },
                  ].map((pkg) => (
                    <button
                      key={pkg.key}
                      type="button"
                      onClick={() => setOrderPackage(pkg.key)}
                      className={`text-left p-4 rounded-xl border-2 transition-all ${
                        orderPackage === pkg.key
                          ? "border-magenta-brand bg-magenta-brand/5 ring-2 ring-magenta-brand/20"
                          : "border-ink/15 hover:border-ink"
                      }`}
                    >
                      <div className="font-bold text-sm text-ink">{pkg.title}</div>
                      <div className="text-xs text-muted-foreground mt-0.5">{pkg.sub}</div>
                    </button>
                  ))}
                </div>
              </div>

              {/* Stole Customization Block */}
              {orderPackage !== "apparel" && (
                <div className="space-y-5 pt-2 border-t">
                  <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 bg-muted/40 p-4 rounded-2xl border">
                    <div className="flex items-center gap-4">
                      <img
                        src={selectedStyle.image}
                        alt={selectedStyle.name}
                        className="w-16 h-16 rounded-xl bg-white border object-contain p-1 shrink-0"
                      />
                      <div>
                        <span className="text-[11px] font-extrabold uppercase tracking-wider text-magenta-brand">
                          Selected Stole Style
                        </span>
                        <div className="font-display text-lg text-ink">
                          Style #{selectedStyle.number}: {selectedStyle.name}
                        </div>
                        <div className="text-xs text-muted-foreground">{selectedStyle.intakeHint}</div>
                      </div>
                    </div>
                    <select
                      value={selectedStyleId}
                      onChange={(e) => setSelectedStyleId(e.target.value)}
                      className="rounded-lg border-2 border-ink/20 bg-white px-3 py-2 text-sm font-semibold"
                    >
                      {STOLE_STYLES.map((s) => (
                        <option key={s.id} value={s.id}>
                          Style #{s.number} — {s.name}
                        </option>
                      ))}
                    </select>
                  </div>

                  <div className="grid sm:grid-cols-2 gap-4">
                    <div>
                      <Label htmlFor="stoleTechnique" className="font-bold">
                        Print Finish
                      </Label>
                      <select
                        id="stoleTechnique"
                        value={stoleTechnique}
                        onChange={(e) => setStoleTechnique(e.target.value)}
                        className="mt-1.5 w-full rounded-md border border-input bg-background px-3 py-2 text-sm"
                      >
                        <option value="All-Over Sublimation (Full Color)">
                          All-Over Sublimation (Photos, Lightning, Kente, Marble)
                        </option>
                        <option value="Classic Colored Satin (Commercial DTF)">
                          Classic Colored Satin (Commercial Ultra HD DTF)
                        </option>
                        <option value="Not Sure — Recommend Best">Not Sure — Recommend Best</option>
                      </select>
                    </div>

                    <div>
                      <Label htmlFor="stoleQty" className="font-bold">
                        Stole Quantity
                      </Label>
                      <select
                        id="stoleQty"
                        value={stoleQty}
                        onChange={(e) => setStoleQty(e.target.value)}
                        className="mt-1.5 w-full rounded-md border border-input bg-background px-3 py-2 text-sm"
                      >
                        <option value="1">1 Stole</option>
                        <option value="2-5">2–5 Stoles</option>
                        <option value="6-11">6–11 Stoles</option>
                        <option value="12-24">12–24 Stoles (Bulk Discount)</option>
                        <option value="25-49">25–49 Stoles (School / Org Discount)</option>
                        <option value="50+">50+ Stoles (Maximum Bulk Savings)</option>
                      </select>
                    </div>
                  </div>

                  <div className="grid sm:grid-cols-3 gap-4">
                    <div>
                      <Label htmlFor="graduateName" className="font-bold">
                        Graduate Name
                      </Label>
                      <Input
                        id="graduateName"
                        placeholder="e.g., Alexis Jordan"
                        value={graduateName}
                        onChange={(e) => setGraduateName(e.target.value)}
                        className="mt-1.5"
                      />
                    </div>
                    <div>
                      <Label htmlFor="schoolName" className="font-bold">
                        School / University
                      </Label>
                      <Input
                        id="schoolName"
                        placeholder="e.g., Westside High School"
                        value={schoolName}
                        onChange={(e) => setSchoolName(e.target.value)}
                        className="mt-1.5"
                      />
                    </div>
                    <div>
                      <Label htmlFor="classYear" className="font-bold">
                        Class Year
                      </Label>
                      <Input
                        id="classYear"
                        placeholder="2027"
                        value={classYear}
                        onChange={(e) => setClassYear(e.target.value)}
                        className="mt-1.5"
                      />
                    </div>
                  </div>

                  <div className="grid sm:grid-cols-2 gap-4">
                    <div>
                      <Label htmlFor="colors" className="font-bold">
                        School / Stole / Lightning Colors
                      </Label>
                      <Input
                        id="colors"
                        placeholder="e.g., Hot Pink & Black, or Forest Green & Orange"
                        value={colors}
                        onChange={(e) => setColors(e.target.value)}
                        className="mt-1.5"
                      />
                    </div>
                    <div>
                      <Label htmlFor="extraText" className="font-bold">
                        Quote, Major, Org Letters, Flag or Jersey #
                      </Label>
                      <Input
                        id="extraText"
                        placeholder="e.g., B.S.N. / #12 / Jamaican Flag / Favorite quote"
                        value={extraText}
                        onChange={(e) => setExtraText(e.target.value)}
                        className="mt-1.5"
                      />
                    </div>
                  </div>
                </div>
              )}

              {/* Apparel Add-Ons Block */}
              {orderPackage !== "stoles" && (
                <div className="space-y-4 pt-4 border-t">
                  <Label className="text-sm font-extrabold uppercase tracking-wider text-ink block">
                    Matching Graduation Apparel (THE GRAD COLLECTION &apos;27)
                  </Label>

                  <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 bg-muted/40 p-4 rounded-2xl border">
                    <div className="flex items-center gap-4">
                      <img
                        src={selectedShirtStyle.image}
                        alt={selectedShirtStyle.name}
                        className="w-16 h-16 rounded-xl bg-white border object-contain p-1 shrink-0"
                      />
                      <div>
                        <span className="text-[11px] font-extrabold uppercase tracking-wider text-magenta-brand">
                          Selected Shirt / Hoodie Design
                        </span>
                        <div className="font-display text-lg text-ink">
                          #{selectedShirtStyle.number}: {selectedShirtStyle.name} ({selectedShirtStyle.startingPrice})
                        </div>
                        <div className="text-xs text-muted-foreground">{selectedShirtStyle.personalizable}</div>
                      </div>
                    </div>
                    <select
                      value={selectedShirtStyleId}
                      onChange={(e) => setSelectedShirtStyleId(e.target.value)}
                      className="rounded-lg border-2 border-ink/20 bg-white px-3 py-2 text-sm font-semibold"
                    >
                      {GRAD_SHIRT_STYLES.map((s) => (
                        <option key={s.id} value={s.id}>
                          #{s.number} — {s.name} ({s.styleLabel})
                        </option>
                      ))}
                    </select>
                  </div>

                  <div>
                    <Label htmlFor="selectedBlank" className="font-bold">
                      Preferred Garment Blank or Family Bundle
                    </Label>
                    <select
                      id="selectedBlank"
                      value={selectedBlank}
                      onChange={(e) => setSelectedBlank(e.target.value)}
                      className="mt-1.5 w-full rounded-md border border-input bg-background px-3 py-2 text-sm"
                    >
                      <option value="Gildan 64000 Softstyle Tee ($24.99)">Gildan 64000 Softstyle Tee ($24.99)</option>
                      <option value="Comfort Colors 1717 Vintage Tee ($29.99)">Comfort Colors 1717 Vintage Tee — Pepper / Ivory / Bay ($29.99)</option>
                      <option value="Personalized Photo Collage / Editorial Tee ($34.99)">Personalized Photo Collage / Editorial Tee ($34.99)</option>
                      <option value="Front + Oversized Back Streetwear Tee ($39.99)">Front + Oversized Back Streetwear / Tour Tee ($39.99)</option>
                      <option value="Gildan 18000 Grad Crewneck ($39.99)">Gildan 18000 Grad Crewneck Sweatshirt ($39.99)</option>
                      <option value="Gildan 18500 Grad Hoodie ($49.99)">Gildan 18500 Grad Hoodie ($49.99)</option>
                      <option value="5-Shirt Graduation Family Bundle ($109.99)">5-Shirt Graduation Family Squad Bundle ($109.99)</option>
                    </select>
                  </div>

                  <div className="flex flex-wrap gap-2">
                    {[
                      "Custom Grad Tees",
                      "Senior Class Hoodies",
                      "Grad Crewneck Sweatshirts",
                      "5-Shirt Family Bundle ($109.99)",
                      "Group Size Collector Link (Free)",
                    ].map((item) => {
                      const active = apparelTypes.includes(item);
                      return (
                        <button
                          key={item}
                          type="button"
                          onClick={() => toggleApparelType(item)}
                          className={`px-3.5 py-2 rounded-full text-xs font-bold border-2 transition-colors ${
                            active
                              ? "bg-ink text-white border-ink"
                              : "bg-white text-ink border-ink/20 hover:border-ink"
                          }`}
                        >
                          {active ? "✓ " : "+ "}
                          {item}
                        </button>
                      );
                    })}
                  </div>
                  <div>
                    <Label htmlFor="apparelQtyNotes" className="font-bold">
                      Approx. Apparel Quantity, Sizes &amp; Design Notes
                    </Label>
                    <Textarea
                      id="apparelQtyNotes"
                      rows={3}
                      placeholder="e.g., 5-shirt family bundle (Mom L, Dad XL, Sis M, Bro L, Grandma XL) on Comfort Colors Pepper + 1 Senior Hoodie..."
                      value={apparelQtyNotes}
                      onChange={(e) => setApparelQtyNotes(e.target.value)}
                      className="mt-1.5"
                    />
                  </div>
                </div>
              )}

              {/* Photo & Logo Upload */}
              <div className="pt-4 border-t">
                <Label className="text-sm font-extrabold uppercase tracking-wider text-ink block mb-2">
                  Upload Photos, School Logos &amp; Mascots (Optional Now — Can Email Later)
                </Label>
                <label className="flex flex-col items-center justify-center border-2 border-dashed border-ink/30 hover:border-magenta-brand rounded-2xl p-6 cursor-pointer bg-muted/30 transition-colors text-center">
                  <Upload className="w-7 h-7 text-magenta-brand mb-2" />
                  <span className="font-bold text-sm text-ink">
                    Click to upload senior portraits, action photos, or school logos
                  </span>
                  <span className="text-xs text-muted-foreground mt-1">
                    JPG, PNG, WEBP or PDF • Up to 12 files • We remove photo backgrounds for free!
                  </span>
                  <input
                    type="file"
                    multiple
                    accept="image/*,.pdf"
                    onChange={handleFilePick}
                    className="hidden"
                  />
                </label>

                {uploadedFiles.length > 0 && (
                  <ul className="mt-3 space-y-2">
                    {uploadedFiles.map((file, idx) => (
                      <li
                        key={`${file.name}-${idx}`}
                        className="flex items-center justify-between text-xs bg-muted/60 rounded-lg px-3 py-2 border"
                      >
                        <span className="font-medium truncate pr-4 flex items-center gap-2">
                          <Camera className="w-3.5 h-3.5 text-magenta-brand shrink-0" />
                          {file.name} ({(file.size / 1024 / 1024).toFixed(2)} MB)
                        </span>
                        <button
                          type="button"
                          onClick={() => removeFile(idx)}
                          className="text-destructive hover:underline flex items-center gap-1 font-bold"
                        >
                          <Trash2 className="w-3.5 h-3.5" /> Remove
                        </button>
                      </li>
                    ))}
                  </ul>
                )}
              </div>

              {/* Contact Info */}
              <div className="pt-4 border-t space-y-4">
                <Label className="text-sm font-extrabold uppercase tracking-wider text-ink block">
                  Where Should We Send Your Free Digital Proof &amp; Quote?
                </Label>
                <div className="grid sm:grid-cols-2 gap-4">
                  <div>
                    <Label htmlFor="customerName" className="font-bold">
                      Your Name *
                    </Label>
                    <Input
                      id="customerName"
                      required
                      placeholder="Full Name"
                      value={customerName}
                      onChange={(e) => setCustomerName(e.target.value)}
                      className="mt-1.5"
                    />
                  </div>
                  <div>
                    <Label htmlFor="customerEmail" className="font-bold">
                      Email Address *
                    </Label>
                    <Input
                      id="customerEmail"
                      type="email"
                      required
                      placeholder="you@email.com"
                      value={customerEmail}
                      onChange={(e) => setCustomerEmail(e.target.value)}
                      className="mt-1.5"
                    />
                  </div>
                </div>
                <div className="grid sm:grid-cols-3 gap-4">
                  <div>
                    <Label htmlFor="customerPhone" className="font-bold">
                      Phone / Text
                    </Label>
                    <Input
                      id="customerPhone"
                      placeholder="(404) 555-0199"
                      value={customerPhone}
                      onChange={(e) => setCustomerPhone(e.target.value)}
                      className="mt-1.5"
                    />
                  </div>
                  <div>
                    <Label htmlFor="gradDate" className="font-bold">
                      Graduation / Event Date
                    </Label>
                    <Input
                      id="gradDate"
                      type="date"
                      value={gradDate}
                      onChange={(e) => setGradDate(e.target.value)}
                      className="mt-1.5"
                    />
                  </div>
                  <div>
                    <Label htmlFor="zipCode" className="font-bold">
                      Shipping ZIP Code
                    </Label>
                    <Input
                      id="zipCode"
                      placeholder="30043"
                      value={zipCode}
                      onChange={(e) => setZipCode(e.target.value)}
                      className="mt-1.5"
                    />
                  </div>
                </div>
              </div>

              <div className="flex justify-center pt-2">
                <ReCAPTCHA
                  sitekey={
                    import.meta.env.VITE_RECAPTCHA_SITE_KEY ||
                    "6LeIxAcTAAAAAJcZVRqyHh71UMIEGNQ_MXjiZKhI"
                  }
                  onChange={(token) => setCaptchaToken(token)}
                />
              </div>

              <Button
                type="submit"
                size="lg"
                disabled={submitting}
                className="w-full h-14 text-base font-extrabold shadow-pop border-2 border-ink bg-magenta-brand hover:bg-magenta-brand/90 text-white"
              >
                <Send className="w-4 h-4 mr-2" />
                {submitting
                  ? "Uploading Photos & Sending Request..."
                  : "Get My Free Graduation Proof & Quote"}
              </Button>

              <p className="text-center text-xs text-muted-foreground">
                Questions or rush school order? Call or text us directly at{" "}
                <a href={`tel:${PRIMARY_PHONE}`} className="font-bold text-ink underline">
                  {PRIMARY_PHONE}
                </a>
                .
              </p>
            </form>
          )}
        </div>
      </section>

      {/* GRADUATION FAQ */}
      <section className="py-16 bg-muted/30 border-t">
        <div className="mx-auto max-w-4xl px-4">
          <h2 className="font-display text-3xl md:text-4xl text-center text-ink mb-8">
            Graduation Stole, Sash &amp; Apparel FAQ
          </h2>
          <div className="space-y-3">
            {GRAD_FAQS.map((item, idx) => {
              const isOpen = openFaq === idx;
              return (
                <div key={item.q} className="bg-white rounded-xl border-2 border-ink/15 overflow-hidden">
                  <button
                    type="button"
                    onClick={() => setOpenFaq(isOpen ? null : idx)}
                    className="w-full px-5 py-4 text-left flex items-center justify-between gap-4 font-bold text-ink"
                  >
                    <span>{item.q}</span>
                    <ChevronDown
                      className={`w-5 h-5 shrink-0 transition-transform ${isOpen ? "rotate-180" : ""}`}
                    />
                  </button>
                  {isOpen && (
                    <div className="px-5 pb-4 text-sm text-muted-foreground leading-relaxed border-t pt-3">
                      {item.a}
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        </div>
      </section>

      {/* TAP-TO-ZOOM LIGHTBOX MODAL */}
      {lightboxItem && (
        <div
          className="fixed inset-0 z-50 bg-black/80 backdrop-blur-sm flex items-center justify-center p-4"
          onClick={() => setLightboxItem(null)}
          role="dialog"
          aria-modal="true"
          aria-label={lightboxItem.title}
        >
          <div
            className="bg-white rounded-3xl border-2 border-ink shadow-2xl max-w-2xl w-full max-h-[92vh] overflow-y-auto relative"
            onClick={(e) => e.stopPropagation()}
          >
            <button
              type="button"
              onClick={() => setLightboxItem(null)}
              aria-label="Close preview"
              className="absolute top-3 right-3 z-20 w-10 h-10 rounded-full bg-ink text-white hover:bg-magenta-brand flex items-center justify-center shadow-md transition-colors"
            >
              <X className="w-5 h-5" />
            </button>

            <div className="bg-[#F7F7F8] p-4 sm:p-6 flex items-center justify-center border-b">
              <img
                src={lightboxItem.image}
                alt={lightboxItem.title}
                className="w-full max-h-[60vh] object-contain rounded-xl"
              />
            </div>

            <div className="p-5 sm:p-6">
              <div className="flex flex-wrap items-start justify-between gap-2">
                <div>
                  <span className="text-xs font-extrabold uppercase tracking-wider text-magenta-brand">
                    {lightboxItem.subtitle}
                  </span>
                  <h3 className="font-display text-2xl text-ink mt-0.5">{lightboxItem.title}</h3>
                </div>
                <span className="text-lg font-black text-magenta-brand">{lightboxItem.price}</span>
              </div>
              <p className="mt-2 text-sm text-muted-foreground leading-relaxed">
                {lightboxItem.details}
              </p>

              <div className="mt-5 flex flex-wrap gap-3">
                <Button
                  type="button"
                  size="lg"
                  className="flex-1 bg-yellow-brand hover:bg-yellow-brand/90 text-ink font-extrabold border-2 border-ink shadow-pop"
                  onClick={() => {
                    const item = lightboxItem;
                    setLightboxItem(null);
                    if (item.stole) {
                      handleSelectStyle(item.stole);
                    } else if (item.shirt) {
                      handleSelectShirtStyle(item.shirt);
                    }
                  }}
                >
                  Customize This {lightboxItem.kind === "stole" ? "Stole / Sash" : "Shirt"} ↓
                </Button>
                <Button
                  type="button"
                  size="lg"
                  variant="outline"
                  className="border-2 border-ink font-bold"
                  onClick={() => setLightboxItem(null)}
                >
                  Close
                </Button>
              </div>
            </div>
          </div>
        </div>
      )}
    </SiteLayout>
  );
}
