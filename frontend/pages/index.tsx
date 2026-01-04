import axios from "axios";
import { useState } from "react";
import { API_BASE } from "../lib/api";

export default function Home() {
  const [companies, setCompanies] = useState<any[]>([]);
  const [search, setSearch] = useState("");
  const [page, setPage] = useState(1);

  const fetchCompanies = async (pageNum: number, searchValue?: string) => {
    const res = await axios.get(`${API_BASE}/api/companies`, {
      params: {
        page: pageNum,
        search: searchValue || undefined,
      },
    });
    setCompanies(res.data.data);
  };

  const handleSearch = () => {
    setPage(1);
    fetchCompanies(1, search.trim());
  };

  const nextPage = () => {
    const newPage = page + 1;
    setPage(newPage);
    fetchCompanies(newPage, search.trim());
  };

  const prevPage = () => {
    if (page === 1) return;
    const newPage = page - 1;
    setPage(newPage);
    fetchCompanies(newPage, search.trim());
  };

  return (
    <div style={{ padding: 20 }}>
      <h1 style={{ fontSize: 26, fontWeight: "bold" }}>
        YC Companies Explorer
      </h1>

      <div style={{ display: "flex", gap: 10, marginTop: 16 }}>
        <input
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") handleSearch();
          }}
          placeholder="Search by name or domain"
          style={{
            flex: 1,
            padding: 10,
            border: "1px solid #ccc",
            color: "black",
          }}
        />

        <button
          onClick={handleSearch}
          style={{
            padding: "10px 16px",
            background: "#2563eb",
            color: "white",
            border: "none",
            cursor: "pointer",
          }}
        >
          Search
        </button>
      </div>

      <table
        width="100%"
        cellPadding={8}
        style={{
          marginTop: 20,
          borderCollapse: "collapse",
          backgroundColor: "white",
          color: "black",
        }}
      >
        <thead>
          <tr style={{ background: "#f3f3f3", color: "black" }}>
            <th align="left">Name</th>
            <th align="left">Domain</th>
            <th align="left">Status</th>
          </tr>
        </thead>

        <tbody>
          {companies.map((c) => (
            <tr key={c.id} style={{ borderBottom: "1px solid #ddd" }}>
              <td style={{ color: "black" }}>
                <a
                  href={`/company/${c.id}`}
                  style={{ color: "black", textDecoration: "none" }}
                >
                  {c.name}
                </a>
              </td>
              <td style={{ color: "black" }}>{c.domain}</td>
              <td style={{ color: "black" }}>
                {c.is_active ? "Active" : "Inactive"}
              </td>
            </tr>
          ))}

          {companies.length === 0 && (
            <tr>
              <td colSpan={3} align="center" style={{ color: "black" }}>
                No companies found
              </td>
            </tr>
          )}
        </tbody>
      </table>

      <div style={{ marginTop: 16 }}>
        <button onClick={prevPage} disabled={page === 1}>
          Prev
        </button>
        <button onClick={nextPage} style={{ marginLeft: 8 }}>
          Next
        </button>
      </div>
    </div>
  );
}
