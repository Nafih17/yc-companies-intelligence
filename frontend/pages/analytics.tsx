import { useEffect, useState } from "react";
import axios from "axios";
import { API_BASE } from "../lib/api";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
} from "recharts";

const COLORS = ["#2563eb", "#16a34a", "#dc2626", "#f59e0b", "#7c3aed"];

export default function Analytics() {
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    axios.get(`${API_BASE}/api/analytics`).then((res) => {
      setData(res.data);
    });
  }, []);

  if (!data) return <div style={{ padding: 20 }}>Loading analytics...</div>;

  return (
    <div style={{ padding: 20 }}>
      <h1 style={{ fontSize: 26, fontWeight: "bold" }}>
        Analytics Dashboard
      </h1>

      <h2 style={{ marginTop: 30 }}>Companies per Batch</h2>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data.batches}>
          <XAxis dataKey="batch" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="count" fill="#2563eb" />
        </BarChart>
      </ResponsiveContainer>

      <h2 style={{ marginTop: 40 }}>Stage Distribution</h2>
      <ResponsiveContainer width="100%" height={300}>
        <PieChart>
          <Pie
            data={data.stages}
            dataKey="count"
            nameKey="stage"
            cx="50%"
            cy="50%"
            outerRadius={100}
            label
          >
            {data.stages.map((_: any, index: number) => (
              <Cell key={index} fill={COLORS[index % COLORS.length]} />
            ))}
          </Pie>
          <Tooltip />
        </PieChart>
      </ResponsiveContainer>

      <h2 style={{ marginTop: 40 }}>Top Locations</h2>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data.locations}>
          <XAxis dataKey="location" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="count" fill="#16a34a" />
        </BarChart>
      </ResponsiveContainer>

      <h2 style={{ marginTop: 40 }}>Most Common Tags</h2>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data.tags}>
          <XAxis dataKey="tag" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="count" fill="#dc2626" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}
