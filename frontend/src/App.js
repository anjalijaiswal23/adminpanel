import './App.scss';
import 'bootstrap/dist/css/bootstrap.min.css';
import { BrowserRouter as Router, Routes, Route} from 'react-router-dom';
import LoginPage from './Components/Authorization/LoginPage';
import PDFUploader from './Components/upload/PDFUploader;';

function App() {
  return (
    <Router>
      <div className="App">
        <Routes>
          <Route path="/" element={<LoginPage />} />
          <Route path="/upload" element={<PDFUploader />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
