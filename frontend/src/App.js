import './App.css';
import React, { useEffect, useState } from "react";

function App() {
  const [notes, setNotes] = useState([]);
  const [form, setForm] = useState({ title: "", writer: "", content: "" });
  const [editId, setEditId] = useState(null); // 수정 중인 note ID

  // 데이터 불러오기
  const fetchNotes = () => {
    fetch("http://localhost:8000/notes")
      .then((res) => res.json())
      .then((data) => setNotes(data)); // note.id는 백엔드에서 주입
  };

  useEffect(() => {
    fetchNotes();
  }, []);

  // 입력값 변경 핸들러
  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  // 회의록 등록 또는 수정
  const handleSubmit = (e) => {
    e.preventDefault();
    const method = editId ? "PUT" : "POST";
    const url = editId
      ? `http://localhost:8000/notes/${editId}`
      : "http://localhost:8000/notes";

    fetch(url, {
      method,
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(form),
    })
      .then((res) => {
        if (!res.ok) throw new Error("등록/수정 실패");
        return res.json();
      })
      .then(() => {
        setForm({ title: "", writer: "", content: "" });
        setEditId(null);
        fetchNotes();
      })
      .catch((err) => {
        console.error(err);
        alert("오류가 발생했습니다.");
      });
  };

  // 회의록 삭제
  const handleDelete = (id) => {
    if (!window.confirm("정말 삭제하시겠습니까?")) return;

    fetch(`http://localhost:8000/notes/${id}`, {
      method: "DELETE",
    })
      .then((res) => {
        if (!res.ok) throw new Error("삭제 실패");
        fetchNotes();
      })
      .catch((err) => {
        console.error("삭제 오류:", err);
        alert("삭제 중 문제가 발생했습니다.");
      });
  };

  // 회의록 수정 시작
  const handleEdit = (note) => {
    setForm({ title: note.title, writer: note.writer, content: note.content });
    setEditId(note.id); // 반드시 note.id 사용
  };

  return (
    <div style={{ padding: "20px", maxWidth: "600px", margin: "auto" }}>
      <h1>📋 회의록 관리 앱</h1>

      <form onSubmit={handleSubmit} style={{ marginBottom: "30px" }}>
        <input
          type="text"
          name="title"
          placeholder="제목"
          value={form.title}
          onChange={handleChange}
          required
          style={{ width: "100%", marginBottom: "10px" }}
        />
        <input
          type="text"
          name="writer"
          placeholder="작성자"
          value={form.writer}
          onChange={handleChange}
          required
          style={{ width: "100%", marginBottom: "10px" }}
        />
        <textarea
          name="content"
          placeholder="내용"
          value={form.content}
          onChange={handleChange}
          required
          rows="3"
          style={{ width: "100%", marginBottom: "10px" }}
        />
        <button type="submit">
          {editId ? "✏ 수정하기" : "➕ 등록하기"}
        </button>
        {editId && (
          <button
            type="button"
            onClick={() => {
              setForm({ title: "", writer: "", content: "" });
              setEditId(null);
            }}
            style={{ marginLeft: "10px" }}
          >
            ❌ 취소
          </button>
        )}
      </form>

      {notes.length === 0 ? (
        <p>불러오는 중...</p>
      ) : (
        <ul>
          {notes.map((note) => (
            <li
              key={note.id}
              style={{
                marginBottom: "20px",
                borderBottom: "1px solid #ccc",
                paddingBottom: "10px",
              }}
            >
              <strong>제목:</strong> {note.title} <br />
              <strong>작성자:</strong> {note.writer} <br />
              <strong>내용:</strong> {note.content} <br />
              <button onClick={() => handleEdit(note)}>✏ 수정</button>
              <button
                onClick={() => handleDelete(note.id)}
                style={{ marginLeft: "10px" }}
              >
                ❌ 삭제
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

export default App;

