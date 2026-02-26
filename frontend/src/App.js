import React, { useEffect, useState } from "react";

function App() {
  const [questions, setQuestions] = useState([]);
  const [answers, setAnswers] = useState({});
  const [result, setResult] = useState(null);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/quiz/Python/")
      .then(res => res.json())
      .then(data => setQuestions(data));
  }, []);

  const handleChange = (questionId, option) => {
    setAnswers({
      ...answers,
      [questionId]: option
    });
  };

  const handleSubmit = () => {
    fetch("http://127.0.0.1:8000/api/submit-quiz/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        user_id: 1,
        skill: "Python",
        answers: answers,
        avg_time_per_question: 10,
        retry_count: 1
      })
    })
      .then(res => res.json())
      .then(data => setResult(data));
  };

  return (
    <div style={{ padding: "20px" }}>
      <h1>Python Quiz</h1>

      {questions.map(q => (
        <div key={q.id}>
          <h3>{q.question_text}</h3>

          {["A", "B", "C", "D"].map(opt => (
            <label key={opt}>
              <input
                type="radio"
                name={`question-${q.id}`}
                value={opt}
                onChange={() => handleChange(q.id, opt)}
              />
              {q[`option_${opt.toLowerCase()}`]}
              <br />
            </label>
          ))}

          <hr />
        </div>
      ))}

      <button onClick={handleSubmit}>Submit Quiz</button>

      {result && (
        <div>
          <h2>Score: {result.score}%</h2>
          <p>Correct: {result.correct_answers}</p>
          <p>Total: {result.total_questions}</p>
        </div>
      )}
    </div>
  );
}

export default App;
