import './App.css';
import React, { useEffect, useState } from "react";

function App() {
  const [notes, setNotes] = useState([]);

  // 백엔드에서 회의록 데이터 불러오기
  useEffect(() => {
    fetch("http://localhost:8000/notes")
      .then((res) => res.json())
      .then((data) => {
        setNotes(data);
      });
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h1>📋 회의록 목록</h1>
      {notes.length === 0 ? (
        <p>불러오는 중...</p>
      ) : (
        <ul>
          {notes.map((note) => (
            <li key={note.id} style={{ marginBottom: "15px" }}>
              <strong>제목:</strong> {note.title} <br />
              <strong>작성자:</strong> {note.writer} <br />
              <strong>내용:</strong> {note.content}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

export default App;
