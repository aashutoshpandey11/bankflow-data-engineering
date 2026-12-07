
@description('Azure deployment location')
param location string = 'southeastasia'

@description('Environment name')
param environmentName string = 'dev'

@description('BankFlow project name')
param projectName string = 'bankflow'

var resourcePrefix = '${projectName}-${environmentName}'

output project string = projectName
output environment string = environmentName
output deploymentLocation string = location
output resourcePrefix string = resourcePrefix


@description('Globally unique name for the BankFlow storage account')
@minLength(3)
@maxLength(24)
param storageAccountName string

resource bankflowStorage 'Microsoft.Storage/storageAccounts@2023-05-01' = {
  name: storageAccountName
  location: location
  kind: 'StorageV2'
  sku: {
    name: 'Standard_LRS'
  }
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
    supportsHttpsTrafficOnly: true
    minimumTlsVersion: 'TLS1_2'
  }
  tags: {
    project: projectName
    environment: environmentName
  }
}

output storageAccountId string = bankflowStorage.id

