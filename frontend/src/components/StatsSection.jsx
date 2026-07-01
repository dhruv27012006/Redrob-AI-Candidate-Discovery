import { useEffect, useState } from "react";
import { motion } from "framer-motion";
import {
  FaUsers,
  FaTrophy,
  FaChartLine,
  FaRobot,
} from "react-icons/fa";

import { getSummary } from "../services/rankingService";

export default function StatsSection() {

  const [stats, setStats] = useState({

    total: 0,

    topScore: 0,

    average: 0,

    leaderboard: []

  });

  const [loading, setLoading] = useState(true);

  useEffect(() => {

    async function loadStats() {

      try {

        const data = await getSummary();

        const leaderboard = data.leaderboard || [];

        const scores = leaderboard.map(c => c.score || 0);

        const average =

          scores.length > 0

            ? (

                scores.reduce((a, b) => a + b, 0) /

                scores.length

              ).toFixed(2)

            : 0;

        setStats({

          total: leaderboard.length,

          topScore: leaderboard[0]?.score || 0,

          average,

          leaderboard

        });

      }

      catch (err) {

        console.log(err);

      }

      finally {

        setLoading(false);

      }

    }

    loadStats();

  }, []);

  const cards = [

    {

      title: "Candidates",

      value: stats.total,

      icon: <FaUsers />

    },

    {

      title: "Top Score",

      value: stats.topScore,

      icon: <FaTrophy />

    },

    {

      title: "Average Score",

      value: stats.average,

      icon: <FaChartLine />

    },

    {

      title: "AI Status",

      value: loading ? "Loading..." : "Ready",

      icon: <FaRobot />

    }

  ];

  return (

    <section className="stats-section">

      <div className="stats-grid">

        {

          cards.map((card, index) => (

            <motion.div

              key={index}

              className="stat-card"

              initial={{ opacity: 0, y: 40 }}

              whileInView={{ opacity: 1, y: 0 }}

              transition={{ delay: index * 0.15 }}

            >

              <div className="stat-icon">

                {card.icon}

              </div>

              <h2>{card.value}</h2>

              <p>{card.title}</p>

            </motion.div>

          ))

        }

      </div>

    </section>

  );

}