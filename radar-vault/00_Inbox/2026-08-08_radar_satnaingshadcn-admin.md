---
type: rss-capture
created: 2026-08-08
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/satnaing/shadcn-admin
---

# satnaing/shadcn-admin

> Nguồn: https://github.com/satnaing/shadcn-admin

Admin Dashboard UI built with Shadcn and Vite. 
 Shadcn Admin Dashboard 
 Admin Dashboard UI crafted with Shadcn and Vite. Built with responsiveness and accessibility in mind. 
 
 
 I've been creating dashboard UIs at work and for my personal projects. I always wanted to make a reusable collection of dashboard UI for future projects; and here it is now. While I've created a few custom components, some of the code is directly adapted from ShadcnUI examples. 
 This is not a starter project (template) though. I'll probably make one in the future. 
 Features 
 Light/dark mode 
 Responsive 
 Accessible 
 With built-in Sidebar component 
 Global search command 
 10+ pages 
 Extra custom components 
 RTL support 
 Customized Components (click to expand) This project uses Shadcn UI components, but some have been slightly modified for better RTL (Right-to-Left) support and other improvements. These customized components differ from the original Shadcn UI versions. 
 If you want to update components using the Shadcn CLI (e.g., npx shadcn@latest add <component> ), it's generally safe for non-customized components. For the listed customized ones, you may need to manually merge changes to preserve the project's modifications and avoid overwriting RTL support or other updates. 
 If you don't require RTL support, you can safely update the 'RTL Updated Components' via the Shadcn CLI, as these changes are primarily for RTL compatibility. The 'Modified Components' may have other customizations to consider. 
 Modified Components 
 scroll-area 
 sonner 
 separator 
 RTL Updated Components 
 alert-dialog 
 calendar 
 command 
 dialog 
 dropdown-menu 
 select 
 table 
 sheet 
 sidebar 
 switch 
 Notes: 
 Modified Components : These have general updates, potentially including RTL adjustments. 
 RTL Updated Components : These have specific changes for RTL language support (e.g., layout, positioning). 
 For implementation details, check the source files in src/components/ui/ . 
 All other Shadcn UI components in the project are standard and can be safely updated via the CLI. 
 Tech Stack 
 UI: ShadcnUI (TailwindCSS + RadixUI) 
 Build Tool: Vite 
 Routing: TanStack Router 
 Type Checking: TypeScript 
 Linting/Formatting: ESLint & Prettier 
 Icons: Lucide Icons , Tabler Icons (Brand icons only) 
 Auth (partial): Clerk 
 Run Locally 
 Clone the project 
 git clone https://github.com/satnaing/shadcn-admin.git Go to the project directory 
 cd shadcn-admin Install dependencies 
 pnpm install Start the server 
 pnpm run dev Sponsoring this project ❤️ 
 If you find this project helpful or use this in your own work, consider sponsoring me to support development and maintenance. You can buy me a coffee as well. Don’t worry, every penny helps. Thank you! 🙏 
 For questions or sponsorship inquiries, feel free to reach out at satnaingdev@gmail.com . 
 Current Sponsor 
 Clerk - authentication and user management for the modern web 
 Author 
 Crafted with 🤍 by @satnaing 
 License 
 Licensed under the MIT License
