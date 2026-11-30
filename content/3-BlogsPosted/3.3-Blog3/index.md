---
title: "Blog 3"
date: 2026-11-29
weight: 3
chapter: false
pre: "<b>3.3. </b>"
---
# Amazon GuardDuty – How to Detect Security Threats on AWS?

## 1. A System Running Normally Does Not Always Mean It Is Secure

When deploying a system on AWS, we often focus on configuring access permissions, protecting data, and controlling network traffic. However, there is another equally important question: how can we identify unusual activities when they occur within the system?

Imagine an EC2 instance that has been running normally. One day, it suddenly starts communicating with a suspicious IP address, or an AWS account begins performing actions that differ from its usual behavior. These signs may indicate a security incident, but detecting every unusual activity through manual monitoring can be difficult for administrators.

This is one of the problems that Amazon GuardDuty is designed to address. The service continuously monitors the AWS environment, analyzes activities, and generates alerts when it identifies signs that may be associated with security threats.

## 2. What Is Amazon GuardDuty?

Amazon GuardDuty is a fully managed threat detection service provided by AWS. Instead of requiring users to build their own log collection and analysis systems, GuardDuty uses available activity data within AWS to identify suspicious behavior.

One notable aspect of GuardDuty is that it does not rely solely on a predefined list of known malicious activities. It also combines Threat Intelligence, Machine Learning, and anomaly detection techniques to analyze activities within an AWS account.

For example, if a resource communicates with a known malicious IP address or an account shows unusual access behavior, GuardDuty can identify these activities and generate findings for administrators to investigate.

In simple terms, GuardDuty acts as a security monitoring layer that helps administrators identify potential risks within their AWS environments.

## 3. What Does GuardDuty Monitor?

To detect potential threats, GuardDuty needs to analyze data that reflects system activities. At its foundational level, the service uses three main data sources:

- **AWS CloudTrail Management Events:** Records management operations and API activities within an AWS account, such as creating resources, changing configurations, or performing actions related to access permissions.
- **VPC Flow Logs:** Provides information about network traffic flowing through network interfaces in a VPC. This data helps GuardDuty identify unusual communication patterns.
- **DNS Query Logs:** Records DNS queries made through Route 53 Resolver, helping detect activities involving suspicious domain names.

Using these data sources, GuardDuty analyzes system activities and compares them against known threat indicators and unusual behavioral patterns.

In addition to its foundational detection capabilities, AWS also provides optional protection plans that extend GuardDuty's monitoring capabilities across different AWS services and environments.

## 4. Some Notable Protection Features

Rather than focusing only on account activities and network traffic, GuardDuty also extends its monitoring capabilities to specific AWS services.

**S3 Protection – Protecting Data in Amazon S3**

Amazon S3 is commonly used to store data, documents, and other important files. Therefore, monitoring data access activities is essential.

S3 Protection analyzes data access events in Amazon S3 to help identify unusual behavior that may indicate unauthorized access or potential data compromise.

**EKS Protection – Monitoring Kubernetes Environments**

For systems running on Amazon EKS, security does not stop at protecting the AWS account. Activities within the Kubernetes cluster also need to be monitored.

EKS Protection analyzes Kubernetes-related activities to identify suspicious behavior, helping strengthen the security monitoring of EKS environments.

**Runtime Monitoring – Monitoring Activities During Execution**

A system may be configured securely, but security issues can still arise when applications and workloads are running.

Runtime Monitoring observes workload behavior during execution across supported environments, including EC2, EKS, and ECS. This allows GuardDuty to detect suspicious activities at the runtime level that may not be fully visible through management events or network traffic monitoring alone.

**Malware Protection – Detecting Malicious Software**

In addition to analyzing activities, GuardDuty can also help detect malware by scanning supported resources.

This feature provides an additional layer of protection by identifying files that may contain malicious software and supporting the security investigation process.

## 5. What Happens When GuardDuty Detects Something Unusual?

Detecting suspicious activity is only the first step. The next important question is how administrators can understand what is happening and determine where to investigate.

When GuardDuty identifies signs of a potential threat, it generates a record called a **Finding**. This record contains information about the detected issue, including the threat type, severity level, affected resources, and other details that support further investigation.

For example, if GuardDuty detects an EC2 instance communicating with an IP address identified as malicious, the Finding may provide information about the affected instance and the suspicious activity.

Administrators can use this information to inspect the related resources, assess the potential impact, and choose appropriate response actions.

In addition, GuardDuty can integrate with Amazon EventBridge to forward Findings to other services. This makes it possible to build automated notification and security response workflows instead of manually checking every alert.

One important distinction is that GuardDuty primarily focuses on threat detection and providing relevant information. It does not automatically resolve every security incident. Actions such as isolating resources, investigating the root cause, or fixing vulnerabilities require separate response procedures.

## 6. What Role Does GuardDuty Play in AWS Security?

Within an AWS environment, no single security service can address every security concern. Each service generally has a specific responsibility.

For example, IAM focuses on identity and access management, AWS WAF helps protect web applications against malicious requests, while Amazon GuardDuty focuses on monitoring activities and detecting potential security threats.

This shows that GuardDuty does not replace other security measures. Instead, it adds threat detection capabilities that help administrators identify potential problems earlier and take appropriate actions.

For systems with many resources and continuous operations, combining different AWS security services can provide more comprehensive monitoring and risk management.

## 7. Conclusion

Amazon GuardDuty addresses an important requirement in cloud computing: protecting a system does not end with its initial security configuration. Continuous monitoring is also necessary to identify unusual activities during system operations.

By analyzing activity data and combining Threat Intelligence with Machine Learning, GuardDuty helps users gain better visibility into the security status of their AWS accounts.

However, detecting a threat does not mean the incident has already been resolved. GuardDuty becomes more effective when combined with appropriate investigation, response, and remediation procedures.

## References

1. Amazon Web Services. *What is Amazon GuardDuty?*  
   https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html

2. Amazon Web Services. *Amazon GuardDuty Features.*  
   https://aws.amazon.com/guardduty/features/

3. Amazon Web Services. *GuardDuty Foundational Data Sources.*  
   https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_data-sources.html

4. Amazon Web Services. *Understanding and Generating Amazon GuardDuty Findings.*  
   https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings.html

5. Amazon Web Services. *Managing Amazon GuardDuty Findings.*  
   https://docs.aws.amazon.com/guardduty/latest/ug/findings_management.html

6. Amazon Web Services. *Getting Started with Amazon GuardDuty.*  
   https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_settingup.html

Link :https://www.facebook.com/groups/awsstudygroupfcj/posts/2353191288779163/?notif_id=1795934838133767&notif_t=group_post_approved&ref=notif

