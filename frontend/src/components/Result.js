import React from "react";

function Result({ result }) {
  if (!result) return null;

  return (
    <div className="result-box">
      <h2>Prediction Result</h2>
      <p><strong>Stage:</strong> {result.stage}</p>
      <p><strong>Confidence:</strong> {(result.confidence * 100).toFixed(2)}%</p>
    </div>
  );
}

export default Result;
