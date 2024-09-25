// Table.js
import React, { useState } from 'react';
import InviteModal from './InviteModal';
const Table = ({ headers, data }) => {
  const [modalShow, setModalShow] = useState(false);

  const handleInvite = () => {
    // Logic to send the invite
    console.log("Invite sent!");
    setModalShow(false);
  };

  return (
    <div className="table-container">
      <div className="table-header">
        <h2>My Team</h2>
        <button className="invite-button" onClick={() => setModalShow(true)}>
          + Invite
        </button>
      </div>
      <table className="custom-table">
        <thead>
          <tr>
            {headers.map((header, index) => (
              <th key={index}>{header}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {data.map((row, rowIndex) => (
            <tr key={rowIndex}>
              {Object.values(row).map((cell, cellIndex) => (
                <td key={cellIndex}>{cell}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>

      {/* Invite Modal */}
      <InviteModal
        show={modalShow}
        onHide={() => setModalShow(false)}
        onInvite={handleInvite}
      />
    </div>
  );
};

export default Table;
