import {
  ResponsiveContainer,
  BarChart,
  Bar,
  PieChart,
  Pie,
  Cell,
  Tooltip,
  XAxis,
  YAxis,
  CartesianGrid,
} from "recharts";

const scoreData = [
  { name: "Python", score: 96 },
  { name: "Java", score: 88 },
  { name: "ML", score: 92 },
  { name: "SQL", score: 84 },
  { name: "Cloud", score: 79 },
];

const pieData = [
  { name: "Selected", value: 72 },
  { name: "Rejected", value: 28 },
];

const COLORS = ["#22c55e", "#ef4444"];

export default function DashboardCharts() {
  return (
    <div className="charts-grid">

      <div className="chart-card">

        <h2>Skill Match Scores</h2>

        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={scoreData}>

            <CartesianGrid strokeDasharray="3 3" />

            <XAxis dataKey="name" />

            <YAxis />

            <Tooltip />

            <Bar
              dataKey="score"
              fill="#38bdf8"
              radius={[8, 8, 0, 0]}
            />

          </BarChart>
        </ResponsiveContainer>

      </div>

      <div className="chart-card">

        <h2>Candidate Selection</h2>

        <ResponsiveContainer width="100%" height={300}>

          <PieChart>

            <Pie
              data={pieData}
              cx="50%"
              cy="50%"
              outerRadius={100}
              dataKey="value"
              label
            >

              {pieData.map((entry, index) => (
                <Cell
                  key={index}
                  fill={COLORS[index]}
                />
              ))}

            </Pie>

            <Tooltip />

          </PieChart>

        </ResponsiveContainer>

      </div>

    </div>
  );
}