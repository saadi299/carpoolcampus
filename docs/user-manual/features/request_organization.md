# Requesting a New Organization

If your university, college, or workplace is not yet listed on CarpoolCampus, you can submit a public request to have it added. Once reviewed and approved by administrators, members with matching email domains will be able to register and start sharing rides.

## Who Can Submit a Request?

Anyone can submit a request. You do not need an existing account or to be logged in.

## Step-by-Step Guide

Follow these steps to submit a request:

1. **Visit the Organizations Directory**
   - Click **Organizations** in the top navigation bar or go to `/organizations/`.
2. **Open the Request Form**
   - Click the **Request an organization** button in the header or in the banner at the bottom of the list page.
   - Alternatively, navigate directly to `/organizations/request/`.
3. **Fill In the Required Fields**
   - **Institution or Organization Name**: Enter the full official name (e.g. *University of Guelph* or *Dalhousie University*).
   - **Primary Email Domain**: Enter the domain used for student and staff email addresses (e.g. `uoguelph.ca` or `dal.ca`). Do not include the `@` symbol or `https://`.
   - **Your Contact Email**: Enter an active email address where administrators can follow up with questions or notify you when the institution is added.
   - **Additional Details (Optional)**: Mention campus locations, estimated carpool demand, transit challenges, or any student union contacts that can help verify the request.
4. **Submit Your Request**
   - Click **Submit Request**.
   - If any field is invalid (such as an improper email or malformed domain), helpful error messages will appear next to the relevant inputs.
5. **Confirmation**
   - Upon successful submission, you will be redirected to the organization list with a green confirmation alert: *"Thank you! Your request to add an organization has been submitted. We will review it and follow up via email."*

## What Happens After Submission?

1. **Review**: Site administrators review incoming requests in the administrative dashboard to verify institution details and email domain syntax.
2. **Approval**: When approved, administrators configure the official organization record, register its primary campus, and add permitted email domains.
3. **Notification**: You receive a follow-up email confirming your institution is live and ready for member registration.

## Demo Walkthrough

To try this feature in development:

1. Ensure the development server is running (`python manage.py runserver`).
2. Visit `http://127.0.0.1:8000/organizations/request/`.
3. Fill out the form with a sample organization (e.g. name: `Mount Allison University`, domain: `mta.ca`, contact: `student@mta.ca`).
4. Click **Submit Request** and verify the success notification on the directory page.
5. Log in to the Django admin at `http://127.0.0.1:8000/admin/` using demo credentials (`admin@carpoolcampus.ca` / password `admin`) and inspect the **Organization Requests** table to see your newly submitted entry with status `New`.
