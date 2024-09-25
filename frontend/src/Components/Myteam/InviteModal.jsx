
import React, { useState } from 'react';
import Button from 'react-bootstrap/Button';
import Modal from 'react-bootstrap/Modal';
import Select from 'react-select';
import Form from 'react-bootstrap/Form';
import { InviteUserApi } from '../../api/auth'; // Import your API function
import { ToastManager } from '../CommonToaster/Toastify';

function InviteModal(props) {
  const [firstName, setFirstName] = useState('');
  const [lastName, setLastName] = useState('');
  const [email, setEmail] = useState('');
  const [role, setRole] = useState('');

  const options = [
    { value: 'ADMIN', label: 'Admin' },
    { value: 'USER', label: 'User' },
  ];

  const handleInvite = async () => {
    const inviteData = {
      email: email,
      first_name: firstName,
      last_name: lastName,
      role: role, 
    };
  
    try {
      const token = localStorage.getItem('token');
      
      const response = await InviteUserApi(inviteData, token);
  
      if (response.success) {
        ToastManager.success(response.message);  
      } else {
        ToastManager.error(response.message || 'Failed to send invite'); 
      }
    } catch (error) {
      console.error('Error sending invite:', error);
      ToastManager.error('An error occurred while sending the invite.');  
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
          Send Invitation
        </Modal.Title>
      </Modal.Header>
      <Modal.Body>
        <Form>
          <Form.Group controlId="formFirstName">
            <Form.Control
              type="text"
              placeholder="First Name"
              value={firstName}
              onChange={(e) => setFirstName(e.target.value)}
            />
          </Form.Group>
          <Form.Group controlId="formLastName">
            <Form.Control
              type="text"
              placeholder="Last Name"
              value={lastName}
              onChange={(e) => setLastName(e.target.value)}
            />
          </Form.Group>
          <Form.Group controlId="formEmail">
            <Form.Control
              type="email"
              placeholder="Email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
            />
          </Form.Group>
          <Form.Group controlId="formRole">
            <Select
              options={options}
              onChange={(selectedOption) => setRole(selectedOption.value)}
            />
          </Form.Group>
        </Form>
      </Modal.Body>
      <Modal.Footer>
        <Button className="invite-button" onClick={handleInvite}>
          Send Invite
        </Button>
      </Modal.Footer>
    </Modal>
  );
}

export default InviteModal;
