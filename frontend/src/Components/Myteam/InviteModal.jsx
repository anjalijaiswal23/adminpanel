import React from 'react';
import Button from 'react-bootstrap/Button';
import Modal from 'react-bootstrap/Modal';

function InviteModal(props) {
  return (
    <Modal
      {...props}
      size="lg"
      aria-labelledby="contained-modal-title-vcenter"
      centered
    >
      <Modal.Header closeButton>
        <Modal.Title id="contained-modal-title-vcenter">
          Invite Team Member
        </Modal.Title>
      </Modal.Header>
      <Modal.Body>
        <h4>Invite a New Member</h4>
        <p>
          Enter the email address of the person you'd like to invite to your team.
        </p>
        <input type="email" placeholder="Email address" />
      </Modal.Body>
      <Modal.Footer>
        <Button onClick={props.onHide}>Close</Button>
        <Button variant="primary" onClick={props.onInvite}>Send Invite</Button>
      </Modal.Footer>
    </Modal>
  );
}

export default InviteModal;
