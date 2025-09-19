def num_unique_emails(emails):
    unique_emails = set()
    for email in emails:
        local, domain = email.split('@')
        local = local.split('+')[0].replace('.','')
        unique_emails.add(local + '@' + domain)
    return len(unique_emails)

emails = ["test.email+alex@leetcode.com", "test.e.mail+bob.cathy@leetcode.com", "testemail+david@lee.tcode.com"] 
print(num_unique_emails(emails))