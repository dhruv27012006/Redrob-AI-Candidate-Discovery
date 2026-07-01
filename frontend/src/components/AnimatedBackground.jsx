import { motion } from "framer-motion";

export default function AnimatedBackground() {
  return (
    <div className="animated-bg">

      <motion.div
        className="blob blob1"
        animate={{
          x: [0, 120, 0],
          y: [0, -100, 0],
          scale: [1, 1.15, 1]
        }}
        transition={{
          duration: 15,
          repeat: Infinity,
          ease: "easeInOut"
        }}
      />

      <motion.div
        className="blob blob2"
        animate={{
          x: [0, -150, 0],
          y: [0, 100, 0],
          scale: [1, 1.2, 1]
        }}
        transition={{
          duration: 18,
          repeat: Infinity,
          ease: "easeInOut"
        }}
      />

      <motion.div
        className="blob blob3"
        animate={{
          x: [0, 100, 0],
          y: [0, 150, 0],
          scale: [1, 1.25, 1]
        }}
        transition={{
          duration: 20,
          repeat: Infinity,
          ease: "easeInOut"
        }}
      />

    </div>
  );
}