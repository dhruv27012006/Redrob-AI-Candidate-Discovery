import AnimatedBackground from "../components/AnimatedBackground";
import Hero from "../components/Hero";
import Navbar from "../components/Navbar";
import UploadBox from "../components/UploadBox";
import StatsSection from "../components/StatsSection";
import FeatureSection from "../components/FeatureSection";
import WorkflowSection from "../components/WorkflowSection";
import DashboardPreview from "../components/DashboardPreview";
import Footer from "../components/Footer";

export default function Home() {
  return (
    <>
      <AnimatedBackground />

      <Navbar />

      <Hero />

      <StatsSection />

      <UploadBox />

      <FeatureSection />

      <WorkflowSection />

      <DashboardPreview />

      <Footer />
    </>
  );
}