# Requesting a New Organization

If your university, college, or institute is not yet listed on CarpoolCampus, you can submit a request to add it. Once reviewed by our administrative team, members with email addresses matching your institution's domain will be able to register and form carpools.

## How to Request Your Organization

Follow these steps to submit an organization request:

1. **Navigate to the Organizations Directory**
   - Click **Organizations** in the main header navigation or visit `/organizations/`.
2. **Click "Request an Organization"**
   - Click the **Request a New Organization** button near the top of the list or in the footer callout (or visit `/organizations/request/` directly).
3. **Fill Out the Request Form**
   - **Institution or Organization Name**: Enter the full official name (e.g., *University of Guelph*).
   - **Primary Email Domain**: Enter your institution's email domain used by students and staff (e.g., `uoguelph.ca`).
   - **Your Contact Email**: Provide a valid email address where we can contact you regarding the status of your request.
   - **Additional Details (Optional)**: Provide additional context such as campus locations or estimated carpool demand.
4. **Submit the Request**
   - Click **Submit Request**.
   - Upon successful submission, a green confirmation message will appear and you will be redirected back to the organization directory.

## What Happens Next?

- Platform administrators review all submitted organization requests in the Django Admin portal (`/admin/organizations/organizationrequest/`).
- Requests are reviewed for domain syntax, school authenticity, and existing coverage.
- Administrators mark requests as **Approved** or **Rejected**.
- Upon approval, the organization and its primary email domain are provisioned in CarpoolCampus so students can sign up.

## Trying It Out (Demo)

You do not need to be logged in to submit an organization request.

1. Open your browser and go to `http://127.0.0.1:8000/organizations/request/`.
2. Fill in sample details:
   - Name: `Conestoga College`
   - Primary Email Domain: `conestogac.on.ca`
   - Contact Email: `student@conestogac.on.ca`
   - Message: `We have a large commuter student body in Kitchener-Waterloo.`
3. Click **Submit Request** to see the success banner on the organization listing page.
4. Log in as an administrator (`admin@example.com` / `password`) and visit `/admin/organizations/organizationrequest/` to view and filter requests by status (*New*, *Approved*, *Rejected*).
