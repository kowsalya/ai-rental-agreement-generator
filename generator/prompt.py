def get_rental_prompt(data):

    pets_clause = "Pets are allowed." if data["allow_pets"] else "Pets are not allowed."
    parking_clause = "Parking space is provided." if data["include_parking"] else "No parking is included."
    late_fee_clause = "Late fee will be applicable for delayed payments." if data["late_fee"] else "No late fee will be charged."
    maintenance_clause = (
        "The landlord will handle maintenance."
        if data["maintenance_by_landlord"]
        else "The tenant will handle minor maintenance."
    )

    return f"""
You are a professional legal assistant in India.

Generate a detailed residential rental agreement.

Details:
- Landlord Name: {data['landlord']}
- Tenant Name: {data['tenant']}
- Property Address: {data['address']}
- Monthly Rent: Rs. {data['rent']}
- Security Deposit: Rs. {data['deposit']}
- Duration: {data['duration']}

Additional Terms:
- {pets_clause}
- {parking_clause}
- {late_fee_clause}
- {maintenance_clause}

Include:
1. Rent Payment Terms
2. Security Deposit Terms
3. Duration & Renewal
4. Termination Clause
5. Maintenance Responsibility
6. Usage Restrictions
7. Legal Jurisdiction (India)

Make it formal and legally structured.

IMPORTANT:
- Do NOT include signature section
- End the document after Legal Jurisdiction
"""