# Mock database for borrower info
mock_db = {
    "borrower1": {
        "outstanding_amount": "₹1,25,000",
        "active_invoices": 3,
        "invoice_details": [
            {"invoice_id": "INV001", "amount": "₹50,000", "due_date": "2024-05-15"},
            {"invoice_id": "INV002", "amount": "₹45,000", "due_date": "2024-06-15"},
            {"invoice_id": "INV003", "amount": "₹30,000", "due_date": "2024-07-01"}
        ],
        "repayment_history": [
            {"date": "2024-03-01", "amount": "₹25,000"},
            {"date": "2024-04-01", "amount": "₹30,000"}
        ]
    }
}
