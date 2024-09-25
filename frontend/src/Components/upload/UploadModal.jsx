import React, { useState } from 'react';
import Modal from 'react-bootstrap/Modal';
import { useNavigate } from 'react-router-dom';

function UploadModal(props) {
  const [fileName, setFileName] = useState(null);
  const navigate = useNavigate();
  const handleFileChange = (event) => {
    const uploadedFile = event.target.files[0];
    if (uploadedFile && uploadedFile.type === 'application/pdf') {
      setFileName(uploadedFile.name);
      navigate('/edit-pdf');
      props.onHide(); 
    } else {
      alert('Please upload a valid PDF file');
    }
  };

  return (
    <Modal
      {...props}
      size="lg"
      aria-labelledby="contained-modal-title-vcenter"
      centered
      className="invite-modal"
    >
      <Modal.Header closeButton>
        <Modal.Title id="contained-modal-title-vcenter">
          Upload PDF File
        </Modal.Title>
      </Modal.Header>
      <Modal.Body>
        <div className="upload-modal">
          <div className="upload-container">
            <h2 className="upload-title">
              Upload your file to edit and modify <span className="highlight">here</span>
            </h2>
            {fileName && <p className="file-name">File: {fileName}</p>}
            <input
              type="file"
              accept="application/pdf"
              onChange={handleFileChange}
              style={{ display: 'none' }}
              id="pdf-upload"
            />
            <label htmlFor="pdf-upload" className="upload-button">
              Upload <span className="upload-icon">↑</span>
            </label>
            <p className="upload-subtitle">or drop PDF here</p>
          </div>
        </div>
      </Modal.Body>
    </Modal>
  );
}

export default UploadModal;
