import React from 'react';

const Table = ({ headers, data }) => {
  return (
    <div className="table-container">
      <div className="table-header">
        <h2>My Team</h2>
        <button className="invite-button">+ Invite</button>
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
    </div>
  );
};

export default Table;