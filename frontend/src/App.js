import './App.scss';
import 'bootstrap/dist/css/bootstrap.min.css';
import LoginPage from './Components/Authorization/LoginPage';
import PDFUploader from './Components/upload/PDFUploader;';

function App() {
  return (
    <div className="App">
      {/* <LoginPage/> */}
      <PDFUploader/>
    </div>
  );
}

export default App;
