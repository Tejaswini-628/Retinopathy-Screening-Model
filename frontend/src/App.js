import React, { useState } from "react";
import ImageUpload from "./components/ImageUpload";
import Result from "./components/Result";
import "./App.css";

function App() {
  const [result, setResult] = useState(null);

  return (
    <div className="app">
      <h1>Retinopathy Screening</h1>
      <p>Upload a fundus image to predict Diabetic Retinopathy stage</p>

      <ImageUpload setResult={setResult} />
      <Result result={result} />
    </div>
  );
}

export default App;
