import { NavLink } from "react-router-dom";
import { motion } from "framer-motion";
import { FaRobot } from "react-icons/fa";

const navItems = [
  { name: "Home", path: "/" },
  { name: "Dashboard", path: "/dashboard" },
  { name: "Results", path: "/results" },
  { name: "About", path: "/about" },
];

export default function Navbar() {
  return (
    <motion.nav
      initial={{ y: -80 }}
      animate={{ y: 0 }}
      transition={{ duration: 0.6 }}
      className="navbar"
    >
      <div className="nav-logo">
        <FaRobot className="logo-icon" />
        <span>Redrob AI</span>
      </div>

      <div className="nav-links">
        {navItems.map((item) => (
          <NavLink
            key={item.path}
            to={item.path}
            className={({ isActive }) =>
              isActive ? "nav-link active" : "nav-link"
            }
          >
            {item.name}
          </NavLink>
        ))}
      </div>
    </motion.nav>
  );
}